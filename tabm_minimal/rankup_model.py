"""Train an ARC/RankUp-style tabular regressor and predict CSVs.

This implementation uses a shared MLP with a regression head and the paper's
two-logit Auxiliary Ranking Classifier (ARC). Optional unlabeled CSV rows are
used by FixMatch consistency on weak/strong feature perturbations. RDA is not
implemented. All 214 numerical predictors are retained.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import random
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import torch
import torch.nn.functional as F
from scipy.stats import spearmanr
from sklearn.model_selection import GroupKFold, GroupShuffleSplit
from sklearn.preprocessing import StandardScaler
from torch import Tensor, nn

TARGETS = ("valence", "arousal")
CSV_TARGETS = ("valence_chunks_weighted_mean", "arousal_chunks_weighted_mean")


class RankUpMLP(nn.Module):
    """Shared tabular representation with scalar regression and ARC outputs."""
    def __init__(self, n_features: int, width: int = 256, dropout: float = 0.2):
        super().__init__()
        self.backbone = nn.Sequential(
            nn.Linear(n_features, width), nn.LayerNorm(width), nn.GELU(), nn.Dropout(dropout),
            nn.Linear(width, width // 2), nn.LayerNorm(width // 2), nn.GELU(), nn.Dropout(dropout),
        )
        self.regression = nn.Linear(width // 2, 1)
        self.arc = nn.Linear(width // 2, 2)

    def forward(self, x: Tensor) -> tuple[Tensor, Tensor]:
        hidden = self.backbone(x)
        return self.regression(hidden).squeeze(-1), self.arc(hidden)


def digest(path: Path) -> str:
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            sha.update(chunk)
    return sha.hexdigest()


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2, allow_nan=False), encoding="utf-8")


def ccc(y: np.ndarray, p: np.ndarray) -> float:
    yc, pc = y - y.mean(), p - p.mean()
    den = np.mean(yc**2) + np.mean(pc**2) + (y.mean() - p.mean())**2
    return float(2 * np.mean(yc * pc) / den) if den else 1.0


def scores(y: np.ndarray, p: np.ndarray) -> dict[str, float | None]:
    rho = float(spearmanr(y, p).statistic) if np.std(p) and np.std(y) else None
    return {"CCC": ccc(y, p), "MAE": float(np.mean(np.abs(y-p))),
            "RMSE": float(np.sqrt(np.mean((y-p)**2))), "Spearman": rho}


def split_indices(frame: pd.DataFrame, seed_offset: int = 0):
    result = []
    for fold, (outer, valid) in enumerate(GroupKFold(5).split(frame, groups=frame.leakage_group)):
        fit_rel, stop_rel = next(GroupShuffleSplit(n_splits=1, test_size=.2,
            random_state=20261128 + fold + seed_offset).split(outer, groups=frame.iloc[outer].leakage_group))
        fit, stop = outer[fit_rel], outer[stop_rel]
        result.append((outer, fit, stop, valid))
    return result


def pairwise_loss(arc: Tensor, y: Tensor) -> Tensor:
    """RankNet-style pairwise CE over a labeled batch using ARC's two logits."""
    pair_logits = arc[:, None, :] - arc[None, :, :]
    delta = y[:, None] - y[None, :]
    mask = delta.abs() > 1e-6
    if not mask.any():
        return pair_logits.sum() * 0.0
    labels = (delta[mask] > 0).long()
    return F.cross_entropy(pair_logits[mask], labels)


def fixmatch_arc_loss(model: nn.Module, ux: Tensor, tau: float,
                      weak_noise: float, strong_noise: float) -> Tensor:
    """FixMatch consistency on pairwise ARC decisions for unlabeled features."""
    if len(ux) < 2:
        return ux.sum() * 0.0
    weak = ux + torch.randn_like(ux) * weak_noise
    strong = ux + torch.randn_like(ux) * strong_noise
    _, weak_arc = model(weak)
    _, strong_arc = model(strong)
    weak_logits = weak_arc[:, None, :] - weak_arc[None, :, :]
    strong_logits = strong_arc[:, None, :] - strong_arc[None, :, :]
    weak_prob = weak_logits.softmax(-1)
    confidence, pseudo = weak_prob.max(-1)
    mask = confidence > tau
    mask.fill_diagonal_(False)
    if not mask.any():
        return strong_logits.sum() * 0.0
    return F.cross_entropy(strong_logits[mask], pseudo[mask])


def fit_network(x: np.ndarray, y: np.ndarray, config: dict[str, Any], seed: int,
                unlabeled: np.ndarray | None = None,
                stopping: tuple[np.ndarray, np.ndarray] | None = None,
                epochs: int | None = None) -> tuple[RankUpMLP, int]:
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    model = RankUpMLP(x.shape[1], config["width"], config["dropout"])
    opt = torch.optim.AdamW(model.parameters(), lr=config["lr"], weight_decay=config["weight_decay"])
    xt = torch.as_tensor(x, dtype=torch.float32); yt = torch.as_tensor(y, dtype=torch.float32)
    ut = torch.as_tensor(unlabeled, dtype=torch.float32) if unlabeled is not None and len(unlabeled) else None
    best, best_state, best_epoch = float("inf"), None, 0
    max_epochs = epochs or config["epochs"]
    for epoch in range(1, max_epochs + 1):
        model.train(); order = torch.randperm(len(xt)); steps = math.ceil(len(xt) / config["batch_size"])
        uorder = torch.randperm(len(ut)) if ut is not None else None
        for step in range(steps):
            ids = order[step*config["batch_size"]:(step+1)*config["batch_size"]]
            bx, by = xt[ids], yt[ids]
            pred, arc = model(bx)
            loss = F.mse_loss(pred, by) + config["rank_weight"] * pairwise_loss(arc, by)
            if ut is not None:
                uids = (uorder[(step*config["batch_size"]):(step+1)*config["batch_size"]])
                if len(uids) < 2:
                    uids = torch.randperm(len(ut))[:min(config["batch_size"], len(ut))]
                uloss = fixmatch_arc_loss(model, ut[uids], config["threshold"],
                                          config["weak_noise"], config["strong_noise"])
                loss = loss + config["unlabeled_weight"] * uloss
            opt.zero_grad(set_to_none=True); loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 5.0); opt.step()
        if stopping is not None:
            model.eval()
            with torch.no_grad():
                sx = torch.as_tensor(stopping[0], dtype=torch.float32)
                sy = stopping[1]
                sp = model(sx)[0].numpy()
            score = 1 - ccc(sy, sp)
            if score < best - 1e-6:
                best, best_epoch = score, epoch
                best_state = copy.deepcopy(model.state_dict())
            if epoch - best_epoch >= config["patience"]:
                break
    if best_state is not None:
        model.load_state_dict(best_state)
    return model, best_epoch or max_epochs


def load_unlabeled(path: Path | None, names: list[str], limit: int, seed: int) -> np.ndarray | None:
    if path is None:
        return None
    rng = np.random.default_rng(seed); reservoir = np.empty((0, len(names)), dtype=np.float32)
    # Bounded uniform reservoir sample so the multi-gigabyte challenge CSV is
    # parsed in chunks and only `limit` feature rows remain in memory.
    for chunk in pd.read_csv(path, usecols=["id", *names], chunksize=50000):
        arr = chunk[names].to_numpy(dtype=np.float32)
        if not np.isfinite(arr).all():
            raise ValueError("Unlabeled features contain nonfinite values.")
        total = len(reservoir) + len(arr)
        keep_n = min(limit, total)
        old_n = int(rng.hypergeometric(len(reservoir), len(arr), keep_n)) if len(reservoir) else 0
        new_n = keep_n - old_n
        old = reservoir[rng.choice(len(reservoir), old_n, replace=False)] if old_n else reservoir[:0]
        new = arr[rng.choice(len(arr), new_n, replace=False)] if new_n else arr[:0]
        reservoir = np.concatenate((old, new), axis=0)
    if not len(reservoir):
        raise ValueError("Unlabeled CSV is empty.")
    return reservoir


def train(args: argparse.Namespace) -> None:
    torch.set_num_threads(args.threads)
    metadata = pq.read_metadata(args.data).metadata or {}
    names = json.loads(metadata[b"feature_names"])
    frame = pd.read_parquet(args.data)
    if len(names) != 214 or not set(names).issubset(frame.columns):
        raise ValueError("Expected the 214 official numeric features.")
    if not set(TARGETS).issubset(frame.columns) or not np.isfinite(frame[[*names,*TARGETS]].to_numpy()).all():
        raise ValueError("Invalid training data or annotations.")
    if not frame[list(TARGETS)].ge(0).all().all() or not frame[list(TARGETS)].le(1).all().all():
        raise ValueError("Labels must be normalized to [0, 1].")
    if "leakage_group" not in frame or frame.leakage_group.isna().any():
        raise ValueError("Training parquet must contain leakage_group for grouped validation.")
    x = frame[names].to_numpy(dtype=np.float32)
    y_all = {t: frame[t].to_numpy(dtype=np.float32) for t in TARGETS}
    unlabeled_raw = load_unlabeled(args.unlabeled, names, args.unlabeled_rows, args.seeds[0])
    output = args.output; output.mkdir(parents=True, exist_ok=True)
    config = {"epochs": args.epochs, "patience": args.patience, "batch_size": args.batch_size,
              "width": args.width, "dropout": args.dropout, "lr": args.lr,
              "weight_decay": args.weight_decay, "rank_weight": args.rank_weight,
              "unlabeled_weight": args.unlabeled_weight, "threshold": args.threshold,
              "weak_noise": args.weak_noise, "strong_noise": args.strong_noise}
    manifest = {"features": names, "targets": list(TARGETS), "seeds": args.seeds,
                "config": config, "rows": len(frame), "grouped_cv": 5,
                "unlabeled_path": str(args.unlabeled) if args.unlabeled else None,
                "unlabeled_rows_used": len(unlabeled_raw) if unlabeled_raw is not None else 0}
    manifest_path = output / "manifest.json"
    if manifest_path.exists() and json.loads(manifest_path.read_text(encoding="utf-8")) != manifest:
        raise ValueError("Output contains another RankUp experiment; choose a new directory.")
    write_json(manifest_path, manifest)
    records, metrics = [], []
    folds = split_indices(frame)
    for target in TARGETS:
        y = y_all[target]
        for seed in args.seeds:
            for fold, (outer, fitting, stopping, valid) in enumerate(folds):
                ckpt_path = output / f"{target}_fold{fold}_seed{seed}.pt"
                if not ckpt_path.exists():
                    scaler_inner = StandardScaler().fit(x[fitting])
                    mean_inner, scale_inner = float(y[fitting].mean()), max(float(y[fitting].std()),1e-8)
                    xi = scaler_inner.transform(x).astype(np.float32)
                    yi = (y - mean_inner) / scale_inner
                    ui = scaler_inner.transform(unlabeled_raw).astype(np.float32) if unlabeled_raw is not None else None
                    _, duration = fit_network(xi[fitting], yi[fitting], config, seed + fold,
                        ui, (xi[stopping], yi[stopping]))
                    scaler = StandardScaler().fit(x[outer]); mean, scale = float(y[outer].mean()), max(float(y[outer].std()),1e-8)
                    xa = scaler.transform(x).astype(np.float32); ya = (y - mean) / scale
                    ua = scaler.transform(unlabeled_raw).astype(np.float32) if unlabeled_raw is not None else None
                    model, _ = fit_network(xa[outer], ya[outer], config, seed + fold, ua, epochs=duration)
                    with torch.no_grad():
                        val_pred = model(torch.as_tensor(xa[valid]))[0].numpy() * scale + mean
                    payload = {"state_dict": model.state_dict(), "features": names, "target": target,
                        "fold": fold, "seed": seed, "config": config,
                        "input_mean": scaler.mean_.tolist(), "input_scale": scaler.scale_.tolist(),
                        "target_mean": mean, "target_scale": scale, "epochs": duration,
                        "validation_prediction": val_pred.tolist()}
                    torch.save(payload, ckpt_path)
                records.append({"path": ckpt_path.name, "sha256": digest(ckpt_path),
                                "target": target, "fold": fold, "seed": seed})
                stored = torch.load(ckpt_path, map_location="cpu", weights_only=True)
                for i, actual in zip(valid, stored["validation_prediction"], strict=True):
                    metrics.append({"id": frame.iloc[i].id, "target": target, "actual": float(y[i]), "prediction": float(actual)})
    write_json(output / "models.json", records)
    pred = pd.DataFrame(metrics)
    oof = pred.groupby("target").apply(lambda g: pd.Series(scores(g.actual.to_numpy(),g.prediction.to_numpy())), include_groups=False).reset_index()
    oof.to_csv(output / "validation_metrics.csv", index=False)
    pred.to_csv(output / "oof_predictions.csv", index=False)
    print(oof.to_string(index=False))


def predict(args: argparse.Namespace) -> None:
    torch.set_num_threads(args.threads)
    manifest = json.loads((args.models / "manifest.json").read_text(encoding="utf-8"))
    names = manifest["features"]; config = manifest["config"]
    records = json.loads((args.models / "models.json").read_text(encoding="utf-8"))
    loaded: dict[str, list[tuple[nn.Module, dict[str, Any]]]] = {t: [] for t in TARGETS}
    for rec in records:
        path = args.models / rec["path"]
        if digest(path) != rec["sha256"]:
            raise ValueError(f"Checkpoint checksum mismatch: {path.name}")
        state = torch.load(path, map_location="cpu", weights_only=True)
        model = RankUpMLP(len(names), config["width"], config["dropout"])
        model.load_state_dict(state["state_dict"]); model.eval()
        loaded[state["target"]].append((model, state))
    identities = {(r["target"],r["fold"],r["seed"]) for r in records}
    expected = {(t,f,s) for t in TARGETS for f in range(5) for s in manifest["seeds"]}
    if identities != expected:
        raise ValueError("Model checkpoint ensemble is incomplete.")
    pieces = []
    for chunk in pd.read_csv(args.input, usecols=["id",*names], chunksize=20000):
        raw = chunk[names].to_numpy(dtype=np.float32)
        if not np.isfinite(raw).all(): raise ValueError("Input features contain nonfinite values.")
        result = chunk[["id"]].copy()
        for target, column in zip(TARGETS, CSV_TARGETS, strict=True):
            total = np.zeros(len(chunk), dtype=np.float64)
            for model, state in loaded[target]:
                z = (raw - np.asarray(state["input_mean"],dtype=np.float32)) / np.asarray(state["input_scale"],dtype=np.float32)
                with torch.no_grad():
                    p = model(torch.as_tensor(z))[0].numpy()
                total += (p * state["target_scale"] + state["target_mean"]) / len(loaded[target])
            result[column] = total
        pieces.append(result); print(f"Predicted {sum(map(len,pieces))} rows",flush=True)
    result = pd.concat(pieces,ignore_index=True)
    if args.template:
        template = pd.read_csv(args.template,usecols=["id"])
        if set(template.id) != set(result.id) or template.id.duplicated().any(): raise ValueError("Template IDs differ.")
        result = result.set_index("id").loc[template.id].reset_index()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    result.to_csv(args.output,index=False,float_format="%.12g")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command",required=True)
    tr = sub.add_parser("train"); tr.add_argument("--data",type=Path,default=Path(__file__).with_name("emobank_train.parquet"))
    tr.add_argument("--unlabeled",type=Path); tr.add_argument("--unlabeled-rows",type=int,default=50000)
    tr.add_argument("--output",type=Path,default=Path("models_rankup")); tr.add_argument("--seeds",nargs="+",type=int,default=[42,17,73])
    tr.add_argument("--epochs",type=int,default=100); tr.add_argument("--patience",type=int,default=15); tr.add_argument("--batch-size",type=int,default=256)
    tr.add_argument("--width",type=int,default=256); tr.add_argument("--dropout",type=float,default=.2); tr.add_argument("--lr",type=float,default=.001)
    tr.add_argument("--weight-decay",type=float,default=.01); tr.add_argument("--rank-weight",type=float,default=.5)
    tr.add_argument("--unlabeled-weight",type=float,default=1.); tr.add_argument("--threshold",type=float,default=.8)
    tr.add_argument("--weak-noise",type=float,default=.01); tr.add_argument("--strong-noise",type=float,default=.1); tr.add_argument("--threads",type=int,default=4)
    pr = sub.add_parser("predict"); pr.add_argument("--models",type=Path,default=Path("models_rankup")); pr.add_argument("--input",type=Path,required=True)
    pr.add_argument("--template",type=Path); pr.add_argument("--output",type=Path,default=Path("predictions_rankup.csv")); pr.add_argument("--threads",type=int,default=4)
    args = parser.parse_args()
    if args.command == "train": train(args)
    else: predict(args)


if __name__ == "__main__":
    main()
