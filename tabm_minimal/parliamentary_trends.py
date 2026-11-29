"""Predict and aggregate TabM emotion scores for parliamentary training rows."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import torch
from numpy.typing import NDArray
from sklearn.preprocessing import StandardScaler
from torch import Tensor, nn

from model import TARGETS, digest
from tabm_model import Configuration, create_model, predict


def main() -> None:
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--models", type=Path, default=base / "models")
    parser.add_argument("--input", type=Path, default=base / "x_train_final.csv")
    parser.add_argument("--output", type=Path, default=base / "parliamentary_trends")
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--chunksize", type=int, default=20000)
    args = parser.parse_args()
    if args.threads < 1 or args.chunksize < 1:
        raise ValueError("threads and chunksize must be positive")

    torch.set_num_threads(args.threads)
    torch.use_deterministic_algorithms(True)
    manifest: dict[str, Any] = json.loads(
        (args.models / "manifest.json").read_text(encoding="utf-8")
    )
    names: list[str] = manifest["features"]
    config = Configuration(**manifest["configuration"])
    records = json.loads((args.models / "models.json").read_text(encoding="utf-8"))
    models: dict[str, list[tuple[nn.Module, dict[str, Any]]]] = {
        target: [] for target in TARGETS
    }
    identities: set[tuple[str, int, int]] = set()
    for record in records:
        checkpoint_path = args.models / record["path"]
        if digest(checkpoint_path) != record["sha256"]:
            raise ValueError(f"Checkpoint checksum mismatch: {checkpoint_path.name}")
        saved = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
        identity = (saved["target"], saved["seed"], saved["fold"])
        if identity in identities or saved["features"] != names:
            raise ValueError("Duplicate or incompatible checkpoint")
        identities.add(identity)
        model = create_model(len(names), config, saved["seed"])
        model.load_state_dict(saved["state_dict"])
        model.eval()
        models[saved["target"]].append((model, saved))
    expected = {
        (target, seed, fold)
        for target in TARGETS
        for seed in manifest["seeds"]
        for fold in range(5)
    }
    if identities != expected:
        raise ValueError("Incomplete TabM checkpoint ensemble")

    args.output.mkdir(parents=True, exist_ok=True)
    row_path = args.output / "predictions_by_row.csv"
    if row_path.exists():
        row_path.unlink()
    total_rows = 0
    invalid_dates = 0
    usecols = ["id", "date", "source", *names]
    for chunk in pd.read_csv(args.input, usecols=usecols, chunksize=args.chunksize):
        if chunk[["id", "date", "source"]].isna().any().any():
            raise ValueError("Missing id, date, or parliament/source")
        raw: NDArray[np.float64] = chunk[names].to_numpy(dtype=np.float64)
        if not np.isfinite(raw).all():
            raise ValueError("Nonfinite model features")
        out = chunk[["id", "date", "source"]].copy()
        parsed_dates = pd.to_datetime(out["date"], errors="coerce")
        invalid_dates += int(parsed_dates.isna().sum())
        for target in TARGETS:
            total = np.zeros(len(chunk), dtype=np.float64)
            for model, saved in models[target]:
                scaled = (raw - np.asarray(saved["input_mean"])) / np.asarray(
                    saved["input_scale"]
                )
                values = predict(
                    model, torch.tensor(scaled, dtype=torch.float32)
                ).numpy()
                total += (
                    values * saved["target_scale"] + saved["target_mean"]
                ) / len(models[target])
            out[target] = total
        if not np.isfinite(out[list(TARGETS)].to_numpy()).all():
            raise ValueError("Nonfinite TabM predictions")
        out.to_csv(
            row_path,
            mode="a",
            header=not row_path.exists() or total_rows == 0,
            index=False,
            float_format="%.8g",
        )
        total_rows += len(chunk)
        print(f"Predicted {total_rows:,} rows", flush=True)

    if not total_rows:
        raise ValueError("Input CSV is empty")
    # Aggregate the row export in a second streaming pass, retaining sufficient
    # statistics for exact monthly means and population standard deviations.
    stats: list[pd.DataFrame] = []
    for chunk in pd.read_csv(row_path, chunksize=args.chunksize):
        chunk["date"] = pd.to_datetime(chunk["date"], errors="coerce")
        chunk = chunk.loc[chunk["date"].notna()].copy()
        if chunk.empty:
            continue
        chunk["month"] = chunk["date"].dt.to_period("M").astype(str)
        stats.append(
            chunk.groupby(["source", "month"], as_index=False).agg(
                n_speeches=("id", "size"),
                valence_mean=("valence", "mean"),
                valence_sum=("valence", "sum"),
                valence_sumsq=("valence", lambda values: values.pow(2).sum()),
                arousal_mean=("arousal", "mean"),
                arousal_sum=("arousal", "sum"),
                arousal_sumsq=("arousal", lambda values: values.pow(2).sum()),
            )
        )
    monthly = pd.concat(stats, ignore_index=True).groupby(
        ["source", "month"], as_index=False
    ).apply(
        lambda group: pd.Series(
            {
                "n_speeches": group.n_speeches.sum(),
                "valence_mean": group.valence_sum.sum() / group.n_speeches.sum(),
                "valence_std": np.sqrt(max(0, group.valence_sumsq.sum() / group.n_speeches.sum() - (group.valence_sum.sum() / group.n_speeches.sum()) ** 2)),
                "arousal_mean": group.arousal_sum.sum() / group.n_speeches.sum(),
                "arousal_std": np.sqrt(max(0, group.arousal_sumsq.sum() / group.n_speeches.sum() - (group.arousal_sum.sum() / group.n_speeches.sum()) ** 2)),
            }
        ),
        include_groups=False,
    ).reset_index()
    monthly = monthly.drop(columns=["index"], errors="ignore")
    monthly.to_csv(args.output / "monthly_trends.csv", index=False, float_format="%.8g")
    print(
        f"Wrote {row_path} and {args.output / 'monthly_trends.csv'}; "
        f"excluded {invalid_dates:,} rows with invalid dates from monthly trends"
    )


if __name__ == "__main__":
    main()
