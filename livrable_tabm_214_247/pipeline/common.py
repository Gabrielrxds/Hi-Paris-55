"""Shared file formats and bounded-memory integrity checks."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any, cast

import pandas as pd
import pyarrow.parquet as pq

ROOT: Path = Path(__file__).resolve().parents[1]


def read_json(path: Path) -> Any:
    """Read UTF-8 JSON.

    Args:
        path: Existing JSON file.

    Returns:
        Deserialized payload.

    Raises:
        OSError: If the file is inaccessible.
        ValueError: If the payload is invalid.
    """
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    """Write finite JSON, creating its parent directory.

    Args:
        path: Output file.
        payload: JSON-compatible value.

    Raises:
        OSError: If writing fails.
        ValueError: If nonfinite or nonserializable values occur.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def file_hash(path: Path) -> str:
    """Compute SHA-256 without loading a complete artifact.

    Args:
        path: File to fingerprint.

    Returns:
        Hexadecimal digest.

    Raises:
        OSError: If reading fails.
    """
    digest: Any = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return cast(str, digest.hexdigest())


def training_data(name: str) -> pd.DataFrame:
    """Load a prepared dataset after checking its frozen identity and row order.

    Args:
        name: Bundled Parquet filename under data/.

    Returns:
        Canonical observations in their original order.

    Raises:
        ValueError: If the dataset does not match the selected training plan.
        OSError: If the dataset or its contract cannot be read.
    """
    expected: dict[str, str] = read_json(ROOT / "config/data_sha256.json")
    path: Path = ROOT / "data" / name
    if name not in expected or file_hash(path) != expected[name]:
        raise ValueError(f"Prepared training dataset changed: {name}")
    return pd.read_parquet(path)


def batches(path: Path, size: int, limit: int | None = None) -> Iterator[pd.DataFrame]:
    """Read CSV or Parquet in bounded row batches with string identifiers.

    Args:
        path: Input table containing an id column.
        size: Maximum rows per yielded batch.
        limit: Optional maximum number of input observations to read.

    Yields:
        Frames in input order with reset local indices.

    Raises:
        ValueError: If format, batch size or identifiers are invalid.
        OSError: If the input is inaccessible.
    """
    if size < 1 or (limit is not None and limit < 1):
        raise ValueError("Batch size and optional row limit must be positive.")
    iterator: Any
    if path.suffix.lower() == ".csv":
        iterator = pd.read_csv(
            path, chunksize=size, nrows=limit, dtype={"id": str}, keep_default_na=False
        )
    elif path.suffix.lower() == ".parquet":
        iterator = (
            batch.to_pandas() for batch in pq.ParquetFile(path).iter_batches(size)
        )
    else:
        raise ValueError("Input must be .csv or .parquet.")
    processed: int = 0
    for frame in iterator:
        if limit is not None:
            frame = frame.iloc[: limit - processed]
        if "id" not in frame or frame.id.isna().any():
            raise ValueError("Every row requires a nonmissing id.")
        frame["id"] = frame.id.astype(str)
        if frame.id.eq("").any():
            raise ValueError("Empty identifiers are invalid.")
        yield frame.reset_index(drop=True)
        processed += len(frame)
        if limit is not None and processed >= limit:
            break
