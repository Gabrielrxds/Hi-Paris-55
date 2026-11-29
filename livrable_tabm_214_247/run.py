"""Command-line entry point for the standalone 214/247-feature delivery."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from time import perf_counter
from typing import Any

ROOT: Path = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "vendor"))

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import torch
from threadpoolctl import threadpool_limits

from features_minimal import FEATURE_NAMES
from features_minimal.extractor import load_resources as load_original_resources
from features_minimal.extractor import transform as extract_original
from pipeline.auxiliary import train_auxiliary
from pipeline.common import batches, file_hash, read_json, write_json
from pipeline.features import NAMES247, Augmenter, languages
from pipeline.inference import AROUSAL, VALENCE, Predictor
from pipeline.training import train_models


def augment(args: argparse.Namespace) -> None:
    """Write separate streaming Parquet datasets for arousal and valence.

    Args:
        args: Input, output, models, batch size and language options.

    Raises:
        ValueError: If observations or feature semantics are invalid.
        OSError: If reading or writing fails.
    """
    output: Path = args.output
    output.mkdir(parents=True, exist_ok=True)
    augmenter: Augmenter = Augmenter.load(args.models)
    writers: dict[str, pq.ParquetWriter] = {}
    seen: set[str] = set()
    try:
        for frame in batches(args.input, args.batch_size):
            identifiers: set[str] = set(frame.id)
            if identifiers & seen:
                raise ValueError("Identifiers must be globally unique.")
            seen.update(identifiers)
            enriched: pd.DataFrame = augmenter.transform(frame, args.language)
            original: pd.DataFrame = frame.drop(
                columns=[name for name in NAMES247[214:] if name in frame]
            )
            for name, table in (("arousal214", original), ("valence247", enriched)):
                arrow: pa.Table = pa.Table.from_pandas(table, preserve_index=False)
                if name not in writers:
                    writers[name] = pq.ParquetWriter(
                        output / f"{name}.tmp", arrow.schema
                    )
                writers[name].write_table(arrow)
    finally:
        for writer in writers.values():
            writer.close()
    if not seen:
        raise ValueError("Input contains no observations.")
    for name in writers:
        (output / f"{name}.tmp").replace(output / f"{name}.parquet")
    write_json(
        output / "manifest.json",
        {
            "rows": len(seen),
            "input_sha256": file_hash(args.input),
            "arousal": "original_214",
            "valence": "247: EN lemma NRC + teacher33 / FR original NRC + student33",
            "features247": list(NAMES247),
            "models": str(args.models),
        },
    )
    print(f"Augmented {len(seen):,} rows: {output}", flush=True)


def duration(seconds: float) -> str:
    """Format elapsed or estimated seconds for progress messages.

    Args:
        seconds: Nonnegative duration in seconds.

    Returns:
        Hours, minutes and seconds separated by colons.
    """
    hours: int
    remainder: int
    hours, remainder = divmod(max(0, int(seconds)), 3600)
    minutes: int
    remaining_seconds: int
    minutes, remaining_seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{remaining_seconds:02d}"


def infer(args: argparse.Namespace) -> None:
    """Predict in bounded feature memory and optionally reorder by a template.

    Args:
        args: Input, output, models, template, language and batch options.

    Raises:
        ValueError: If identifiers, template coverage or predictions are invalid.
        OSError: If required artifacts cannot be accessed.
    """
    print("[1/3] Chargement des modèles et préparation de l'inférence...", flush=True)
    template: pd.DataFrame | None = None
    total: int | None = None
    if args.template is not None:
        template = pd.read_csv(
            args.template, usecols=["id"], dtype=str, keep_default_na=False
        )
        total = len(template)
    elif args.input.suffix.lower() == ".parquet":
        total = pq.ParquetFile(args.input).metadata.num_rows
    if total is not None and args.nrows is not None:
        total = min(total, args.nrows)
    predictor: Predictor = Predictor.load(args.models)
    print("[2/3] Prédiction : arousal 214 et valence 247 FR/EN.", flush=True)
    parts: list[pd.DataFrame] = []
    processed: int = 0
    started: float = perf_counter()
    for number, frame in enumerate(
        batches(args.input, args.batch_size, args.nrows), start=1
    ):
        parts.append(predictor.transform(frame, args.language))
        processed += len(frame)
        elapsed: float = perf_counter() - started
        rate: float = processed / max(elapsed, 1e-9)
        coverage: str = f"{processed:,} lignes"
        estimate: str = ""
        if total is not None and total > 0:
            coverage = (
                f"{processed:,}/{total:,} lignes ({100 * processed / total:.1f} %)"
            )
            estimate = f" | restant ~{duration(max(0, total - processed) / rate)}"
        print(
            f"Bloc {number} | {coverage} | {rate:.1f} lignes/s"
            f" | écoulé {duration(elapsed)}{estimate}",
            flush=True,
        )
    if not parts:
        raise ValueError("Input contains no observations.")
    result: pd.DataFrame = pd.concat(parts, ignore_index=True)
    if result.id.duplicated().any():
        raise ValueError("Identifiers must be globally unique.")
    print("[3/3] Alignement, écriture du CSV et calcul des empreintes...", flush=True)
    if template is not None:
        if (
            template.id.duplicated().any()
            or len(template) != len(result)
            or set(template.id) != set(result.id)
        ):
            raise ValueError("Template must cover exactly the same unique ids.")
        result = template.merge(result, on="id", how="left", validate="one_to_one")
    if args.clip:
        result[[VALENCE, AROUSAL]] = result[[VALENCE, AROUSAL]].clip(0, 1)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path = args.output.with_suffix(".tmp")
    result.to_csv(temporary, index=False, float_format="%.12g", lineterminator="\n")
    temporary.replace(args.output)
    write_json(
        args.output.with_suffix(".json"),
        {
            "rows": len(result),
            "input_row_limit": args.nrows,
            "input_sha256": file_hash(args.input),
            "registry_sha256": file_hash(args.models / "registry.json"),
            "output_sha256": file_hash(args.output),
            "clipped": args.clip,
            "ranges": {
                name: [float(result[name].min()), float(result[name].max())]
                for name in (VALENCE, AROUSAL)
            },
        },
    )
    print(f"Created {args.output}: {len(result):,} rows", flush=True)


def extract(args: argparse.Namespace) -> None:
    """Rebuild original English features using the bundled GloVe and NRC.

    Args:
        args: English raw-text input, output Parquet and batch options.

    Raises:
        ValueError: If texts are not explicitly English or contain invalid data.
        OSError: If resources or input files are unavailable.
    """
    resources: Any = load_original_resources(
        text
        for frame in batches(args.input, args.batch_size)
        for text in frame.clean_text
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path = args.output.with_suffix(".tmp")
    writer: pq.ParquetWriter | None = None
    try:
        for frame in batches(args.input, args.batch_size):
            languages(frame, "en")
            values: Any = extract_original(frame.clean_text.tolist(), resources)
            base: pd.DataFrame = frame.drop(
                columns=[name for name in NAMES247 if name in frame]
            )
            table: pa.Table = pa.Table.from_pandas(
                pd.concat((base, pd.DataFrame(values, columns=FEATURE_NAMES)), axis=1),
                preserve_index=False,
            )
            if writer is None:
                writer = pq.ParquetWriter(temporary, table.schema)
            writer.write_table(table)
    finally:
        if writer is not None:
            writer.close()
    if writer is None:
        raise ValueError("No texts to extract.")
    temporary.replace(args.output)
    print(f"Created original English 214 features: {args.output}", flush=True)


def verify() -> None:
    """Verify package integrity and parity against the historical submission axes.

    Raises:
        ValueError: If a bundled file has changed.
        AssertionError: If inference differs from the historical reference.
    """
    manifest: dict[str, str] = read_json(ROOT / "SHA256.json")
    for relative, digest in manifest.items():
        if file_hash(ROOT / relative) != digest:
            raise ValueError(f"Package checksum differs: {relative}")
    frame: pd.DataFrame = pd.read_parquet(ROOT / "examples/input214.parquet")
    expected: pd.DataFrame = pd.read_csv(
        ROOT / "examples/expected.csv", dtype={"id": str}, keep_default_na=False
    )
    actual: pd.DataFrame = Predictor.load(ROOT / "models").transform(frame)
    np.testing.assert_array_equal(actual.id, expected.id)
    np.testing.assert_allclose(
        actual[[VALENCE, AROUSAL]], expected[[VALENCE, AROUSAL]], atol=2e-7, rtol=0
    )
    print(f"Verified {len(manifest)} files and {len(frame)} mixed FR/EN predictions.")


def main() -> None:
    """Dispatch reproducible CPU commands with four deterministic compute threads.

    Raises:
        ValueError: If options, data or model artifacts are invalid.
        OSError: If an input or output cannot be accessed.
    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--threads", type=int, default=4)
    commands: Any = parser.add_subparsers(dest="command", required=True)
    for name in ("predict", "augment", "extract214"):
        command: argparse.ArgumentParser = commands.add_parser(name)
        command.add_argument("--input", type=Path, required=True)
        command.add_argument("--output", type=Path, required=True)
        command.add_argument("--batch-size", type=int, default=4096)
        if name != "extract214":
            command.add_argument("--models", type=Path, default=ROOT / "models")
            command.add_argument("--language", choices=("en", "fr"))
        if name == "predict":
            command.add_argument("--template", type=Path)
            command.add_argument("--clip", action="store_true")
            command.add_argument("--nrows", type=int)
    aux: argparse.ArgumentParser = commands.add_parser("train-aux")
    aux.add_argument("--models", type=Path, default=ROOT / "models_retrained")
    aux.add_argument(
        "--stage",
        choices=("all", "go-en", "yelp-en", "go-fr", "yelp-fr"),
        default="all",
    )
    train: argparse.ArgumentParser = commands.add_parser("train-tabm")
    train.add_argument("--models", type=Path, default=ROOT / "models_retrained")
    train.add_argument("--target", choices=("all", "arousal", "valence"), default="all")
    train.add_argument("--seed", type=int, choices=(42, 17, 73))
    train.add_argument("--fold", type=int, choices=range(5))
    train.add_argument("--route", choices=("en", "fr"))
    commands.add_parser("verify")
    args: argparse.Namespace = parser.parse_args()
    if args.threads < 1:
        parser.error("--threads must be positive")
    if args.command == "predict" and args.nrows is not None and args.nrows < 1:
        parser.error("--nrows must be positive")
    torch.set_num_threads(args.threads)
    torch.use_deterministic_algorithms(True)
    with threadpool_limits(limits=args.threads):
        if args.command == "train-aux":
            train_auxiliary(args.models, args.stage)
        elif args.command == "train-tabm":
            train_models(args.models, args.target, args.seed, args.fold, args.route)
        elif args.command == "augment":
            augment(args)
        elif args.command == "predict":
            infer(args)
        elif args.command == "extract214":
            extract(args)
        else:
            verify()


if __name__ == "__main__":
    main()
