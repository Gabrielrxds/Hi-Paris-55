"""Load and average supplied 50-dimensional GloVe word embeddings."""

from __future__ import annotations

import re
from collections.abc import Mapping
from pathlib import Path
from typing import TypeAlias

import numpy as np
from numpy.typing import NDArray

FloatArray: TypeAlias = NDArray[np.float32]
DIMENSIONS: int = 50
WORD_PATTERN: str = r"[^\W\d_]+"


def tokens_for(text: str) -> list[str]:
    """Extract lowercase embedding tokens, retaining repetitions.

    Args:
        text: Unmodified English text.

    Returns:
        Letter-only tokens in their original order.
    """
    return re.findall(WORD_PATTERN, text.lower())


def load_vectors(
    path: Path, vocabulary: frozenset[str]
) -> dict[str, FloatArray]:
    """Stream a GloVe text file and retain only the required vocabulary.

    Args:
        path: UTF-8 file containing a word and 50 space-separated coordinates.
        vocabulary: Words needed by the input corpus.

    Returns:
        Known, nonzero float32 vectors. Unknown words are omitted.

    Raises:
        OSError: If the file cannot be read.
        ValueError: If a requested vector has an invalid size or
            nonfinite values.
    """
    vectors: dict[str, FloatArray] = {}
    with path.open(encoding="utf-8") as source:
        if not vocabulary:
            return vectors
        for line in source:
            word, _, coordinates = line.rstrip().partition(" ")
            if word not in vocabulary:
                continue
            vector: FloatArray = np.fromstring(
                coordinates, sep=" ", dtype=np.float32
            )
            if vector.shape != (DIMENSIONS,) or not np.isfinite(vector).all():
                raise ValueError(
                    f"Invalid 50-dimensional vector for {word!r}."
                )
            if np.any(vector):
                vectors[word] = vector
    return vectors


def mean_embedding(
    tokens: list[str], vectors: Mapping[str, FloatArray]
) -> FloatArray:
    """Average recognized occurrences using a constant-size accumulator.

    Args:
        tokens: Ordered tokens, including repetitions.
        vectors: Nonzero word vectors; unknown words contribute no
            observations.

    Returns:
        Float32 mean with 50 coordinates, or zeros when no word is recognized.
    """
    total: FloatArray = np.zeros(DIMENSIONS, dtype=np.float32)
    count: int = 0
    for token in tokens:
        vector: FloatArray | None = vectors.get(token)
        if vector is not None:
            np.add(total, vector, out=total)
            count += 1
    if count:
        np.divide(total, np.float32(count), out=total)
    return total
