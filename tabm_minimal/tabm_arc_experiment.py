"""Train/evaluate TabM augmented with ARC+FixMatch, then predict challenge CSVs."""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import torch
from sklearn.preprocessing import StandardScaler
from torch import Tensor, nn

from model import CSV_TARGETS, TARGETS, digest, folds, scores, write_json
from tabm_model import Configuration
from tabm_arc_model import TabMARC, fit_arc, predict


def load_unlabeled(path: Path | None, features: list[str], limit: int, seed: int) -> np.ndarray | None:
    if path is None:
        return None
    rng = np.random.default_rng(seed)
    reservoir = np.empty((0, len(features)), dtype=np.float32)
    for chunk in pd.read_csv(path, usecols=["id", *features], chunksize=50000):
        rows = chunk[features].to_numpy(dtype=np.float32)
        if not np.isfinite(rows).all():
            raise ValueError("Unlabeled features contain nonfinite values.")
        size = min(limit, len(reservoir) + len(rows))
        old_n = int(rng.hypergeometric(len(reservoir), len(rows), size)) if len(reservoir) else 0
        new_n = size - old_n
        old = reservoir[rng.choice(len(reservoir), old_n, replace=False)] if old_n else reservoir[:0]
        new = rows[rng.choice(len(rows), new_n, replace=False)] if new_n else rows[:0]
        reservoir = np.concatenate((old, new), axis=0)
    if not len(reservoir):
        raise ValueError("Unlabeled feature file is empty.")
    return reservoir


def train(args: argparse.Namespace) -> None:
    torch.set_num_threads(args.threads)
    torch.use_deterministic_algorithms(True)
    config = Configuration(epochs=args.epochs)
    metadata = pq.read_metadata(args.data).metadata or {}
    features: list[str] = json.loads(metadata[b"feature_names"])
    frame = pd.read_parquet(args.data)
    if len(features) != 214 or frame.id.duplicated().any() or not set(features).issubset(frame):
        raise ValueError("Expected unique IDs and the 214 official features.")
    if frame[["document", "text_key", "leakage_group"]].isna().any().any():
        raise ValueError("Missing leakage groups in the annotated data.")
    if not np.isfinite(frame[[*features, *TARGETS]].to_numpy()).all():
        raise ValueError("Nonfinite annotated training values.")
    x = frame[features].to_numpy(dtype=np.float64)
    target_arrays = {t: frame[t].to_numpy(dtype=np.float64) for t in TARGETS}
    unlabeled_raw = load_unlabeled(args.unlabeled, features, args.unlabeled_rows, args.seeds[0])
    arc_config = {"rank_weight": args.rank_weight, "unlabeled_weight": args.unlabeled_weight,
                  "threshold": args.threshold, "weak_noise": args.weak_noise,
                  "strong_noise": args.strong_noise, "unlabeled_batch_size": args.unlabeled_batch_size,
                  "unlabeled_rows": len(unlabeled_raw) if unlabeled_raw is not None else 0}
    manifest = {"features": features, "targets": list(TARGETS),
                "seeds": args.seeds, "tabm_config": asdict(config),
                "arc_config": arc_config, "folds": 5, "rows": len(frame),
                "data_sha256": digest(args.data),
                "unlabeled_path": str(args.unlabeled) if args.unlabeled else None}
    args.output.mkdir(parents=True, exist_ok=True)
    mp = args.output / "manifest.json"
    if mp.exists() and json.loads(mp.read_text(encoding="utf-8")) != manifest:
        raise ValueError("Output directory belongs to a different experiment.")
    write_json(mp, manifest)
    all_records: list[dict[str, Any]] = []
    oof_frames: list[pd.DataFrame] = []
    partitions = folds(frame)
    for target in TARGETS:
        y = target_arrays[target]
        for seed in args.seeds:
            for number, (outer, fitting, stopping, valid) in enumerate(partitions):
                path = args.output / f"{target}_fold{number}_seed{seed}.pt"
                if not path.exists():
                    inner_scaler = StandardScaler().fit(x[fitting])
                    inner_mean = float(y[fitting].mean()); inner_scale = max(float(y[fitting].std()), 1e-8)
                    inner_x = torch.tensor(inner_scaler.transform(x), dtype=torch.float32)
                    inner_y = torch.tensor((y - inner_mean) / inner_scale, dtype=torch.float32)
                    inner_u = (torch.tensor(inner_scaler.transform(unlabeled_raw), dtype=torch.float32)
                               if unlabeled_raw is not None else None)
                    _, duration, _ = fit_arc(
                        inner_x[fitting], inner_y[fitting], config, seed,
                        (inner_x[stopping], inner_y[stopping]), unlabeled=inner_u,
                        rank_weight=args.rank_weight, unlabeled_weight=args.unlabeled_weight,
                        threshold=args.threshold, weak_noise=args.weak_noise,
                        strong_noise=args.strong_noise,
                        unlabeled_batch_size=args.unlabeled_batch_size,
                    )
                    scaler = StandardScaler().fit(x[outer])
                    mean = float(y[outer].mean()); scale = max(float(y[outer].std()), 1e-8)
                    outer_x = torch.tensor(scaler.transform(x), dtype=torch.float32)
                    outer_y = torch.tensor((y - mean) / scale, dtype=torch.float32)
                    outer_u = (torch.tensor(scaler.transform(unlabeled_raw), dtype=torch.float32)
                               if unlabeled_raw is not None else None)
                    model, _, _ = fit_arc(
                        outer_x[outer], outer_y[outer], config, seed, epochs=duration,
                        unlabeled=outer_u, rank_weight=args.rank_weight,
                        unlabeled_weight=args.unlabeled_weight, threshold=args.threshold,
                        weak_noise=args.weak_noise, strong_noise=args.strong_noise,
                        unlabeled_batch_size=args.unlabeled_batch_size,
                    )
                    pred = predict(model, outer_x[valid]).numpy() * scale + mean
                    payload = {"state_dict": model.state_dict(), "features": features,
                        "target": target, "fold": number, "seed": seed,
                        "tabm_config": asdict(config), "arc_config": arc_config,
                        "input_mean": scaler.mean_.tolist(), "input_scale": scaler.scale_.tolist(),
                        "target_mean": mean, "target_scale": scale, "epochs": duration,
                        "validation_prediction": pred.tolist()}
                    torch.save(payload, path)
                saved = torch.load(path, map_location="cpu", weights_only=True)
                pred = np.asarray(saved["validation_prediction"], dtype=np.float64)
                part = frame.iloc[valid][["id"]].copy()
                part["target"], part["seed"], part["fold"] = target, seed, number
                part["actual"], part["prediction"] = y[valid], pred
                oof_frames.append(part)
                all_records.append({"path": path.name, "sha256": digest(path),
                                    "target": target, "fold": number, "seed": seed})
                print(f"{target} seed={seed} fold={number} epochs={saved['epochs']}", flush=True)
    raw = pd.concat(oof_frames, ignore_index=True)
    raw.to_csv(args.output / "oof_by_seed.csv", index=False)
    averaged = raw.groupby(["id", "target"], as_index=False).agg(
        actual=("actual", "first"), prediction=("prediction", "mean"))
    averaged.to_csv(args.output / "oof_predictions.csv", index=False)
    report = pd.DataFrame([{"target": target, **scores(g.actual.to_numpy(), g.prediction.to_numpy())}
                           for target, g in averaged.groupby("target")])
    report.to_csv(args.output / "validation_metrics.csv", index=False)
    write_json(args.output / "models.json", all_records)
    print(report.to_string(index=False))


def infer(args: argparse.Namespace) -> None:
    torch.set_num_threads(args.threads)
    manifest = json.loads((args.models / "manifest.json").read_text(encoding="utf-8"))
    features, tc, ac = manifest["features"], manifest["tabm_config"], manifest["arc_config"]
    config = Configuration(**tc)
    grouped: dict[str, list[tuple[nn.Module, dict[str, Any]]]] = {t: [] for t in TARGETS}
    records = json.loads((args.models / "models.json").read_text(encoding="utf-8"))
    for rec in records:
        path = args.models / rec["path"]
        if digest(path) != rec["sha256"]:
            raise ValueError(f"Checkpoint checksum mismatch: {path.name}")
        state = torch.load(path, map_location="cpu", weights_only=True)
        model = TabMARC(len(features), config, state["seed"])
        model.load_state_dict(state["state_dict"]); model.eval()
        grouped[state["target"]].append((model, state))
    expected = {(t, f, s) for t in TARGETS for f in range(5) for s in manifest["seeds"]}
    if {(r["target"], r["fold"], r["seed"]) for r in records} != expected:
        raise ValueError("Incomplete TabM+ARC checkpoint ensemble.")
    outputs = []
    for chunk in pd.read_csv(args.input, usecols=["id", *features], chunksize=20000):
        raw = chunk[features].to_numpy(dtype=np.float64)
        if not np.isfinite(raw).all(): raise ValueError("Input has nonfinite features.")
        out = chunk[["id"]].copy()
        for target, column in zip(TARGETS, CSV_TARGETS, strict=True):
            total = np.zeros(len(chunk), dtype=np.float64)
            for model, state in grouped[target]:
                z = torch.tensor((raw - np.asarray(state["input_mean"])) /
                                 np.asarray(state["input_scale"]), dtype=torch.float32)
                total += (predict(model, z).numpy() * state["target_scale"] + state["target_mean"]) / len(grouped[target])
            out[column] = total
        outputs.append(out); print(f"Predicted {sum(map(len, outputs))} rows", flush=True)
    result = pd.concat(outputs, ignore_index=True)
    if args.template:
        template = pd.read_csv(args.template, usecols=["id"])
        if template.id.duplicated().any() or set(template.id) != set(result.id):
            raise ValueError("Template IDs differ from prediction IDs.")
        result = result.set_index("id").loc[template.id].reset_index()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(args.output, index=False, float_format="%.12g")


def main() -> None:
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    tr = sub.add_parser("train")
    tr.add_argument("--data", type=Path, default=base/"emobank_train.parquet")
    tr.add_argument("--unlabeled", type=Path, default=base/"x_train_final.csv")
    tr.add_argument("--unlabeled-rows", type=int, default=50000)
    tr.add_argument("--output", type=Path, default=base/"models_tabm_arc_fixmatch")
    tr.add_argument("--seeds", nargs="+", type=int, default=[42, 17, 73])
    tr.add_argument("--epochs", type=int, default=100); tr.add_argument("--threads", type=int, default=4)
    tr.add_argument("--rank-weight", type=float, default=.5); tr.add_argument("--unlabeled-weight", type=float, default=1.)
    tr.add_argument("--threshold", type=float, default=.8); tr.add_argument("--weak-noise", type=float, default=.01)
    tr.add_argument("--strong-noise", type=float, default=.1); tr.add_argument("--unlabeled-batch-size", type=int, default=128)
    pr = sub.add_parser("predict"); pr.add_argument("--models", type=Path, default=base/"models_tabm_arc_fixmatch")
    pr.add_argument("--input", type=Path, default=base/"x_test_final.csv"); pr.add_argument("--template", type=Path, default=base/"y_test_zero.csv")
    pr.add_argument("--output", type=Path, default=base/"predictions_tabm_arc_fixmatch.csv"); pr.add_argument("--threads", type=int, default=4)
    args = parser.parse_args()
    train(args) if args.command == "train" else infer(args)


if __name__ == "__main__":
    main()
