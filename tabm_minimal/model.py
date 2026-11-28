"""Train TabM from Parquet, predict CSV features, and score labeled CSV files."""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import torch
from numpy.typing import NDArray
from scipy.stats import spearmanr
from sklearn.model_selection import GroupKFold, GroupShuffleSplit
from sklearn.preprocessing import StandardScaler
from torch import Tensor, nn

from tabm_model import Configuration, create_model, fit, predict

TARGETS: tuple[str, ...] = ("valence", "arousal")
CSV_TARGETS: tuple[str, ...] = (
    "valence_chunks_weighted_mean",
    "arousal_chunks_weighted_mean",
)


def digest(path: Path) -> str:
    """Hash a file in bounded memory.

    Args:
        path: File to fingerprint.

    Returns:
        SHA-256 hexadecimal digest.

    Raises:
        OSError: If reading fails.
    """
    value: Any = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1048576), b""):
            value.update(chunk)
    return value.hexdigest()


def write_json(path: Path, value: Any) -> None:
    """Write finite UTF-8 JSON.

    Args:
        path: Destination path.
        value: JSON-serializable metadata.

    Raises:
        OSError: If writing fails.
        ValueError: If metadata contain nonfinite values.
    """
    path.write_text(json.dumps(value, indent=2, allow_nan=False), encoding="utf-8")


def scores(
    actual: NDArray[np.float64], predicted: NDArray[np.float64]
) -> dict[str, float | None]:
    """Calculate population Lin CCC and standard regression diagnostics.

    Args:
        actual: Ground-truth scores on the normalized [0, 1] scale.
        predicted: Aligned unclipped model predictions.

    Returns:
        CCC, MAE, RMSE and Spearman; undefined Spearman is None.

    Raises:
        ValueError: If arrays are empty, nonfinite or misaligned.
    """
    if (
        actual.ndim != 1
        or actual.shape != predicted.shape
        or not len(actual)
        or not np.isfinite([actual, predicted]).all()
    ):
        raise ValueError("Expected aligned nonempty finite score vectors.")
    centered_y: NDArray[np.float64] = actual - actual.mean()
    centered_p: NDArray[np.float64] = predicted - predicted.mean()
    denominator: float = float(
        np.mean(centered_y**2)
        + np.mean(centered_p**2)
        + (actual.mean() - predicted.mean()) ** 2
    )
    ccc: float = (
        float(np.clip(2 * np.mean(centered_y * centered_p) / denominator, -1, 1))
        if denominator
        else 1.0
    )
    rho: float = (
        float(spearmanr(actual, predicted).statistic)
        if np.std(actual) > 0 and np.std(predicted) > 0
        else float("nan")
    )
    return {
        "CCC": ccc,
        "MAE": float(np.abs(actual - predicted).mean()),
        "RMSE": float(np.sqrt(np.mean((actual - predicted) ** 2))),
        "Spearman": rho if np.isfinite(rho) else None,
    }


def folds(frame: pd.DataFrame) -> list[tuple[NDArray[np.int64], ...]]:
    """Build the original five document-component folds and inner stopping splits.

    Args:
        frame: Original ordered training rows with frozen leakage groups.

    Returns:
        Tuples of outer training, inner fitting, stopping and validation indices.

    Raises:
        ValueError: If documents, duplicate texts or components cross partitions.
    """
    result: list[tuple[NDArray[np.int64], ...]] = []
    training: NDArray[np.int64]
    validation: NDArray[np.int64]
    for number, (training, validation) in enumerate(
        GroupKFold(5).split(frame, groups=frame.leakage_group)
    ):
        fitting, stopping = next(
            GroupShuffleSplit(
                n_splits=1, test_size=0.2, random_state=20261128 + number
            ).split(training, groups=frame.iloc[training].leakage_group)
        )
        fitting, stopping = training[fitting], training[stopping]
        partitions: tuple[NDArray[np.int64], ...] = (fitting, stopping, validation)
        for position, left in enumerate(partitions):
            for right in partitions[position + 1 :]:
                for column in ("document", "text_key", "leakage_group"):
                    if set(frame.iloc[left][column]) & set(frame.iloc[right][column]):
                        raise ValueError(f"Leakage across partitions: {column}")
        result.append((training, fitting, stopping, validation))
    return result


def train(args: argparse.Namespace) -> None:
    """Train the exact regularized five-fold, three-seed ensemble from Parquet.

    Args:
        args: Data path, output directory, CPU threads, epochs and seeds.

    Raises:
        ValueError: If data, settings, checkpoints or OOF coverage are invalid.
        OSError: If data or artifacts cannot be read or written.
    """
    torch.set_num_threads(args.threads)
    torch.use_deterministic_algorithms(True)
    config: Configuration = Configuration(epochs=args.epochs)
    metadata: dict[bytes, bytes] = pq.read_metadata(args.data).metadata or {}
    names: list[str] = json.loads(metadata[b"feature_names"])
    frame: pd.DataFrame = pd.read_parquet(args.data)
    if (
        len(names) != 214
        or len(set(names)) != 214
        or frame.id.duplicated().any()
        or frame[["document", "text_key", "leakage_group"]].isna().any().any()
        or not np.isfinite(frame[[*names, *TARGETS]].to_numpy()).all()
        or not frame[list(TARGETS)].ge(0).all().all()
        or not frame[list(TARGETS)].le(1).all().all()
    ):
        raise ValueError("Invalid training schema or annotations.")
    partitions: list[tuple[NDArray[np.int64], ...]] = folds(frame)
    output: Path = args.output
    output.mkdir(parents=True, exist_ok=True)
    manifest: dict[str, Any] = {
        "configuration": asdict(config),
        "seeds": args.seeds,
        "threads": args.threads,
        "features": names,
        "parquet_sha256": digest(args.data),
        "code_sha256": {
            name: digest(Path(__file__).with_name(name))
            for name in ("model.py", "tabm_model.py")
        },
        "torch": torch.__version__,
        "rows": len(frame),
        "folds": [
            {
                key: indices.tolist()
                for key, indices in zip(
                    ("training", "fitting", "stopping", "validation"), part, strict=True
                )
            }
            for part in partitions
        ],
    }
    manifest_path: Path = output / "manifest.json"
    if (
        manifest_path.exists()
        and json.loads(manifest_path.read_text(encoding="utf-8")) != manifest
    ):
        raise ValueError("Output contains another experiment; choose a new directory.")
    write_json(manifest_path, manifest)
    x: NDArray[np.float64] = frame[names].to_numpy(dtype=np.float64)
    rows: list[pd.DataFrame] = []
    models: list[dict[str, str | int]] = []
    for target in TARGETS:
        y: NDArray[np.float64] = frame[target].to_numpy(dtype=np.float64)
        for seed in args.seeds:
            for number, (training, fitting, stopping, validation) in enumerate(
                partitions
            ):
                path: Path = output / f"{target}_fold{number}_seed{seed}.pt"
                if not path.exists():
                    inner_scaler: StandardScaler = StandardScaler().fit(x[fitting])
                    inner_mean: float = float(y[fitting].mean())
                    inner_scale: float = max(float(y[fitting].std()), 1e-8)
                    inner_x: Tensor = torch.tensor(
                        inner_scaler.transform(x), dtype=torch.float32
                    )
                    inner_y: Tensor = torch.tensor(
                        (y - inner_mean) / inner_scale, dtype=torch.float32
                    )
                    _, duration, _ = fit(
                        inner_x[fitting],
                        inner_y[fitting],
                        config,
                        seed,
                        (inner_x[stopping], inner_y[stopping]),
                    )
                    scaler: StandardScaler = StandardScaler().fit(x[training])
                    mean: float = float(y[training].mean())
                    scale: float = max(float(y[training].std()), 1e-8)
                    all_x: Tensor = torch.tensor(
                        scaler.transform(x), dtype=torch.float32
                    )
                    all_y: Tensor = torch.tensor(
                        (y - mean) / scale, dtype=torch.float32
                    )
                    model, _, _ = fit(
                        all_x[training], all_y[training], config, seed, epochs=duration
                    )
                    predicted: NDArray[np.float32] = (
                        predict(model, all_x[validation]).numpy() * scale + mean
                    )
                    saved: dict[str, Any] = {
                        "state_dict": model.state_dict(),
                        "features": names,
                        "input_mean": scaler.mean_.tolist(),
                        "input_scale": scaler.scale_.tolist(),
                        "target_mean": mean,
                        "target_scale": scale,
                        "configuration": asdict(config),
                        "seed": seed,
                        "fold": number,
                        "target": target,
                        "epochs": duration,
                        "validation_prediction": predicted.tolist(),
                    }
                    temporary: Path = path.with_suffix(".tmp")
                    torch.save(saved, temporary)
                    temporary.replace(path)
                    write_json(
                        path.with_suffix(".sha256.json"), {"sha256": digest(path)}
                    )
                if (
                    digest(path)
                    != json.loads(path.with_suffix(".sha256.json").read_text())[
                        "sha256"
                    ]
                ):
                    raise ValueError("Cached model changed.")
                checkpoint: dict[str, Any] = torch.load(
                    path, weights_only=True, map_location="cpu"
                )
                if checkpoint["features"] != names or checkpoint[
                    "configuration"
                ] != asdict(config):
                    raise ValueError("Checkpoint schema differs from the experiment.")
                result: pd.DataFrame = frame.iloc[validation][["id"]].copy()
                result["target"], result["seed"], result["fold"] = target, seed, number
                result["actual"] = y[validation]
                result["prediction"] = checkpoint["validation_prediction"]
                rows.append(result)
                models.append(
                    {
                        "path": path.name,
                        "sha256": digest(path),
                        "target": target,
                        "seed": seed,
                        "fold": number,
                    }
                )
                print(
                    f"{target} seed={seed} fold={number} epochs={checkpoint['epochs']}",
                    flush=True,
                )
    raw: pd.DataFrame = pd.concat(rows, ignore_index=True)
    if raw.duplicated(["id", "target", "seed"]).any() or len(raw) != len(
        frame
    ) * 2 * len(args.seeds):
        raise ValueError("Invalid OOF coverage.")
    raw.to_csv(output / "oof_by_seed.csv", index=False)
    ensemble: pd.DataFrame = raw.groupby(["id", "target"], as_index=False).agg(
        actual=("actual", "first"), prediction=("prediction", "mean")
    )
    ensemble.to_csv(output / "oof_predictions.csv", index=False)
    summary: pd.DataFrame = pd.DataFrame(
        [
            {
                "target": target,
                **scores(part.actual.to_numpy(), part.prediction.to_numpy()),
            }
            for target, part in ensemble.groupby("target")
        ]
    )
    summary.to_csv(output / "validation_metrics.csv", index=False)
    write_json(output / "models.json", models)
    print(summary.to_string(index=False))


def infer(args: argparse.Namespace) -> None:
    """Predict CSV rows with the exact equally weighted fold-and-seed ensemble.

    Args:
        args: Models, feature CSV, optional template, output and CPU threads.

    Raises:
        ValueError: If model coverage, CSV IDs, features or predictions are invalid.
        OSError: If input or output files cannot be accessed.
    """
    torch.set_num_threads(args.threads)
    torch.use_deterministic_algorithms(True)
    manifest: dict[str, Any] = json.loads((args.models / "manifest.json").read_text())
    names: list[str] = manifest["features"]
    records: list[dict[str, Any]] = json.loads(
        (args.models / "models.json").read_text()
    )
    models: dict[str, list[tuple[nn.Module, dict[str, Any]]]] = {
        target: [] for target in TARGETS
    }
    identities: set[tuple[str, int, int]] = set()
    for record in records:
        path: Path = args.models / record["path"]
        if digest(path) != record["sha256"]:
            raise ValueError("Checkpoint checksum mismatch.")
        saved: dict[str, Any] = torch.load(path, weights_only=True, map_location="cpu")
        identity: tuple[str, int, int] = (saved["target"], saved["seed"], saved["fold"])
        if (
            identity in identities
            or saved["features"] != names
            or saved["configuration"] != manifest["configuration"]
        ):
            raise ValueError("Duplicate or incompatible checkpoint.")
        identities.add(identity)
        model: nn.Module = create_model(
            len(names), Configuration(**saved["configuration"]), saved["seed"]
        )
        model.load_state_dict(saved["state_dict"])
        models[saved["target"]].append((model, saved))
    expected: set[tuple[str, int, int]] = {
        (target, seed, fold)
        for target in TARGETS
        for seed in manifest["seeds"]
        for fold in range(5)
    }
    if identities != expected:
        raise ValueError("Incomplete ensemble coverage.")
    parts: list[pd.DataFrame] = []
    for chunk in pd.read_csv(args.input, usecols=["id", *names], chunksize=20000):
        x: NDArray[np.float64] = chunk[names].to_numpy(dtype=np.float64)
        if not np.isfinite(x).all():
            raise ValueError("Nonfinite test features.")
        part: pd.DataFrame = chunk[["id"]].copy()
        for target, column in zip(TARGETS, CSV_TARGETS, strict=True):
            total: NDArray[np.float64] = np.zeros(len(chunk))
            for model, saved in models[target]:
                inputs: Tensor = torch.tensor(
                    (x - np.asarray(saved["input_mean"]))
                    / np.asarray(saved["input_scale"]),
                    dtype=torch.float32,
                )
                total += (
                    predict(model, inputs).numpy().astype(float) * saved["target_scale"]
                    + saved["target_mean"]
                ) / len(models[target])
            part[column] = total
        parts.append(part)
        print(f"Predicted {sum(len(part) for part in parts)} rows", flush=True)
    if not parts:
        raise ValueError("Empty input CSV.")
    result: pd.DataFrame = pd.concat(parts, ignore_index=True)
    if (
        result.id.isna().any()
        or result.id.duplicated().any()
        or not np.isfinite(result[list(CSV_TARGETS)]).all().all()
    ):
        raise ValueError("Invalid prediction IDs or values.")
    if args.template:
        template: pd.DataFrame = pd.read_csv(args.template, usecols=["id"])
        if (
            template.id.isna().any()
            or template.id.duplicated().any()
            or set(template.id) != set(result.id)
        ):
            raise ValueError("Template IDs differ from predicted IDs.")
        result = result.set_index("id").loc[template.id].reset_index()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(args.output, index=False, float_format="%.12g")


def evaluate(args: argparse.Namespace) -> None:
    """Evaluate labeled CSVs after strict one-to-one ID alignment.

    Args:
        args: Prediction and true-label CSV files and optional score destination.

    Raises:
        ValueError: If IDs, scores or annotation scale are invalid or labels are placeholders.
        OSError: If CSV files cannot be read or written.
    """
    frames: list[pd.DataFrame] = []
    for path in (args.labels, args.predictions):
        frame: pd.DataFrame = pd.read_csv(path)
        frame = frame.rename(columns=dict(zip(CSV_TARGETS, TARGETS, strict=True)))
        if frame.id.isna().any() or frame.id.duplicated().any():
            raise ValueError("Label and prediction IDs must be unique and nonmissing.")
        frames.append(frame.set_index("id")[list(TARGETS)])
    actual, predicted = frames
    if set(actual.index) != set(predicted.index):
        raise ValueError("Prediction and true-label IDs differ.")
    predicted = predicted.loc[actual.index]
    if (
        not np.isfinite(actual.to_numpy()).all()
        or not actual.ge(0).all().all()
        or not actual.le(1).all().all()
    ):
        raise ValueError("True labels must be finite and normalized to [0, 1].")
    if (actual.to_numpy() == 0).all():
        raise ValueError(
            "All-zero labels are the submission template, not annotated ground truth."
        )
    result: pd.DataFrame = pd.DataFrame(
        [
            {
                "target": target,
                **scores(actual[target].to_numpy(), predicted[target].to_numpy()),
            }
            for target in TARGETS
        ]
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        result.to_csv(args.output, index=False)
    print(result.to_string(index=False))


def main() -> None:
    """Dispatch standalone training, prediction or labeled evaluation commands.

    Raises:
        ValueError: If numeric command-line settings are invalid.
    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    training = commands.add_parser("train")
    training.add_argument(
        "--data", type=Path, default=Path(__file__).with_name("emobank_train.parquet")
    )
    training.add_argument("--output", type=Path, default=Path("models"))
    training.add_argument("--seeds", nargs="+", type=int, default=[42, 17, 73])
    training.add_argument("--epochs", type=int, default=100)
    training.add_argument("--threads", type=int, default=4)
    inference = commands.add_parser("predict")
    inference.add_argument("--models", type=Path, default=Path("models"))
    inference.add_argument("--input", type=Path, required=True)
    inference.add_argument("--template", type=Path)
    inference.add_argument("--output", type=Path, default=Path("predictions.csv"))
    inference.add_argument("--threads", type=int, default=4)
    evaluation = commands.add_parser("evaluate")
    evaluation.add_argument("--labels", type=Path, required=True)
    evaluation.add_argument("--predictions", type=Path, required=True)
    evaluation.add_argument("--output", type=Path)
    args: argparse.Namespace = parser.parse_args()
    if args.command == "train":
        if (
            args.epochs < 1
            or args.threads < 1
            or not args.seeds
            or len(set(args.seeds)) != len(args.seeds)
        ):
            raise ValueError("Invalid epochs, threads or seeds.")
        train(args)
    elif args.command == "predict":
        if args.threads < 1:
            raise ValueError("Threads must be positive.")
        infer(args)
    else:
        evaluate(args)


if __name__ == "__main__":
    main()
