"""Reconstruct the selected TabM models without replaying the Optuna search."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import torch
from numpy.typing import NDArray
from sklearn.preprocessing import StandardScaler
from torch import Tensor, nn

from features_minimal import FEATURE_NAMES
from pipeline.common import ROOT, file_hash, read_json, training_data, write_json
from pipeline.features import NAMES247, Augmenter
from pipeline.network import Configuration, fit


def train_models(
    directory: Path,
    target: str,
    seed: int | None,
    fold_number: int | None,
    route: str | None,
) -> None:
    """Refit canonical models with frozen folds, seeds and selected epoch counts.

    Args:
        directory: Destination, containing the four encoders for valence.
        target: all, arousal or valence.
        seed: Optional restriction to one seed for parity checks.
        fold_number: Optional restriction to one arousal fold.
        route: Optional restriction to one valence language branch.

    Raises:
        ValueError: If data ordering differs from the canonical 8062-row corpus.
        OSError: If required data or encoders cannot be read.
    """
    frame: pd.DataFrame = training_data("emobank_train214.parquet")
    folds: list[dict[str, Any]] = read_json(ROOT / "config/folds.json")
    plan: list[dict[str, Any]] = read_json(ROOT / "config/training_plan.json")
    if len(frame) != 8062 or not frame.split.eq("train").all():
        raise ValueError("Frozen training plan requires canonical EmoBank train.")
    matrices: dict[str, NDArray[np.float64]] = {
        "arousal": frame[list(FEATURE_NAMES)].to_numpy(np.float64)
    }
    selected: list[dict[str, Any]] = [
        record
        for record in plan
        if (target == "all" or record["target"] == target)
        and (seed is None or record["seed"] == seed)
        and (fold_number is None or record["fold"] == fold_number)
        and (route is None or record["language"] == route)
    ]
    if not selected:
        raise ValueError("No models match the requested restrictions.")
    if any(record["target"] == "valence" for record in selected):
        augmenter: Augmenter = Augmenter.load(directory)
        for language in {record["language"] for record in selected} - {"all"}:
            augmented: pd.DataFrame = augmenter.transform(
                frame, language="en", enrich_english=language == "en"
            )
            # Original full refits rounded inputs to float32 before float64 scaling.
            matrices[language] = (
                augmented[list(NAMES247)].to_numpy(np.float32).astype(np.float64)
            )
    registry_path: Path = directory / "registry.json"
    registry: list[dict[str, Any]] = (
        read_json(registry_path) if registry_path.exists() else []
    )
    for record in selected:
        axis: str = record["target"]
        values: NDArray[np.float64] = matrices[
            "arousal" if axis == "arousal" else record["language"]
        ]
        indices: NDArray[np.int64] = (
            np.asarray(folds[record["fold"]]["training"], dtype=np.int64)
            if axis == "arousal"
            else np.arange(len(frame), dtype=np.int64)
        )
        actual: NDArray[np.float64] = frame[axis].to_numpy(np.float64)[indices]
        scaler: StandardScaler = StandardScaler().fit(values[indices])
        mean: float = float(actual.mean())
        scale: float = max(float(actual.std()), 1e-8)
        inputs: Tensor = torch.tensor(
            scaler.transform(values[indices]), dtype=torch.float32
        )
        labels: Tensor = torch.tensor((actual - mean) / scale, dtype=torch.float32)
        model: nn.Module
        model, _ = fit(
            inputs,
            labels,
            Configuration(**record["configuration"]),
            record["seed"],
            "weighted" if axis == "arousal" else "ccc_only",
            epochs=record["epochs"],
        )
        saved: dict[str, Any] = {
            "state_dict": model.state_dict(),
            "features": list(FEATURE_NAMES if axis == "arousal" else NAMES247),
            "input_mean": scaler.mean_.tolist(),
            "input_scale": scaler.scale_.tolist(),
            "target_mean": mean,
            "target_scale": scale,
            "configuration": record["configuration"],
            "seed": record["seed"],
            "epochs": record["epochs"],
            "target": axis,
            "fold": record["fold"],
            "language": record["language"],
            "training_rows": len(indices),
        }
        path: Path = directory / record["path"]
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary: Path = path.with_suffix(".tmp")
        torch.save(saved, temporary)
        temporary.replace(path)
        updated: dict[str, Any] = {**record, "sha256": file_hash(path)}
        registry = [item for item in registry if item["path"] != record["path"]]
        registry.append(updated)
        write_json(registry_path, registry)
        print(f"Fitted {path.name}: {record['epochs']} epochs", flush=True)
