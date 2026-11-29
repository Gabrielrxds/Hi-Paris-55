"""Public interface for the 214 reconstructed challenge features."""

from __future__ import annotations

import json
import math
import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from numpy.typing import ArrayLike

from .cues import CueLists, load_cues
from .embeddings import (
    DIMENSIONS,
    FloatArray,
    load_vectors,
    mean_embedding,
    tokens_for,
)
from .english import calculate as english_features
from .native import calculate as native_features
from .nrc import Lexicon, calculate as lexical_features, load_lexicon
from .surface import calculate as surface_features

ROOT: Path = Path(__file__).resolve().parent


def feature_names() -> tuple[str, ...]:
    """Read the frozen challenge feature order.

    Returns:
        Exactly 214 unique column names, excluding metadata and targets.

    Raises:
        OSError: If the schema cannot be read.
        ValueError: If the stored schema is invalid.
    """
    payload: object = json.loads(
        (ROOT / "feature_names.json").read_text("utf-8")
    )
    if (
        not isinstance(payload, list)
        or len(payload) != 214
        or not all(isinstance(name, str) for name in payload)
        or len(set(payload)) != 214
    ):
        raise ValueError("Expected exactly 214 unique string feature names.")
    return tuple(payload)


FEATURE_NAMES: tuple[str, ...] = feature_names()


@dataclass(frozen=True, slots=True)
class Resources:
    """Frozen resources shared by all texts in a corpus.

    Attributes:
        english: English cue families.
        native: Native cue families.
        base: Base negation and interruption cues.
        lexicon: Raw NRC VAD ratings.
        vectors: Required GloVe vectors, or None for supplied document
            embeddings.
        vocabulary: Corpus vocabulary used to filter the GloVe file.
    """

    english: CueLists
    native: CueLists
    base: CueLists
    lexicon: Lexicon
    vectors: dict[str, FloatArray] | None
    vocabulary: frozenset[str]


def load_resources(
    texts: Iterable[str] = (),
    *,
    glove_path: Path | None = None,
    precomputed_embeddings: bool = False,
) -> Resources:
    """Load bundled lexicons and the GloVe vocabulary required by a corpus.

    Args:
        texts: Corpus texts; consumed once to collect the embedding vocabulary.
        glove_path: Optional replacement for the bundled GloVe 6B 50d file.
        precomputed_embeddings: Skip GloVe loading when means are
            supplied directly.

    Returns:
        Reusable resources independent of the original project directory.

    Raises:
        OSError: If a required local resource cannot be read.
        TypeError: If a corpus item is not a string.
        ValueError: If a cue list, lexicon or requested vector is invalid.
    """
    directory: Path = ROOT / "resources"
    vocabulary: set[str] = set()
    if not precomputed_embeddings:
        for text in texts:
            if not isinstance(text, str):
                raise TypeError("Each text must be a string.")
            vocabulary.update(tokens_for(text))
    frozen_vocabulary: frozenset[str] = frozenset(vocabulary)
    return Resources(
        english=load_cues(directory / "en_cue_lists.json"),
        native=load_cues(directory / "native_cue_lists.json"),
        base=load_cues(directory / "base_cue_lists.json"),
        lexicon=load_lexicon(directory / "NRC-VAD-v2.1-official.txt"),
        vectors=(
            None
            if precomputed_embeddings
            else load_vectors(
                (
                    glove_path
                    if glove_path is not None
                    else directory / "glove.6B.50d.txt"
                ),
                frozen_vocabulary,
            )
        ),
        vocabulary=frozen_vocabulary,
    )


def calculate(
    text: str, resources: Resources, embedding: ArrayLike | None = None
) -> dict[str, float]:
    """Calculate all 214 features for one text in the challenge column order.

    Args:
        text: Unmodified English clean_text.
        resources: Loaded lexicons and optional corpus word embeddings.
        embedding: Optional precomputed GloVe mean with shape (50,).

    Returns:
        Ordered feature names mapped to finite float32 values as Python floats.

    Raises:
        TypeError: If text is not a string.
        ValueError: If the embedding is invalid, missing, or outside
            loaded vocabulary.
        KeyError: If a required cue family or feature is missing.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string.")
    vector: FloatArray
    if embedding is None:
        if resources.vectors is None:
            raise ValueError(
                "A precomputed GloVe mean is required for this resource set."
            )
        tokens: list[str] = tokens_for(text)
        if not resources.vocabulary.issuperset(tokens):
            raise ValueError(
                "Load resources with every input text before calculation."
            )
        vector = mean_embedding(tokens, resources.vectors)
    else:
        vector = np.asarray(embedding, dtype=np.float32)
        if vector.shape != (DIMENSIONS,) or not np.isfinite(vector).all():
            raise ValueError("Expected a finite GloVe mean with shape (50,).")
    values: dict[str, float] = surface_features(text)
    words: list[str] = re.findall(r"[^\W\d_]+", text.casefold())
    values["negation_word_fraction"] = float(
        np.float32(
            sum(word in resources.base["negation"] for word in words)
            / max(len(words), 1)
        )
    )
    values["interruption_cue_present"] = float(
        bool(set(words) & resources.base["interruption"])
    )
    values.update(english_features(text, resources.english))
    values.update(native_features(text, resources.native))
    values.update(
        lexical_features(
            text,
            resources.lexicon,
            resources.english["negation"],
            resources.english["intensifier"],
        )
    )
    values.update(
        {f"glove_mean_{i:02d}": float(value) for i, value in enumerate(vector)}
    )
    if len(values) != len(FEATURE_NAMES) or not all(
        math.isfinite(value) for value in values.values()
    ):
        raise ValueError("Expected exactly 214 finite feature values.")
    return {name: values[name] for name in FEATURE_NAMES}


def transform(
    texts: Sequence[str],
    resources: Resources,
    embeddings: ArrayLike | None = None,
) -> FloatArray:
    """Build a feature matrix from aligned texts and optional GloVe means.

    Args:
        texts: Ordered English texts.
        resources: Resources loaded for this corpus.
        embeddings: Optional numeric array with shape (len(texts), 50).

    Returns:
        Float32 matrix with shape (len(texts), 214), ordered by FEATURE_NAMES.

    Raises:
        TypeError: If a text is not a string.
        ValueError: If embedding shapes or individual feature inputs are
            invalid.
        KeyError: If a required resource family or feature is missing.
    """
    means: FloatArray | None = (
        None
        if embeddings is None
        else np.asarray(embeddings, dtype=np.float32)
    )
    if means is not None and means.shape != (len(texts), DIMENSIONS):
        raise ValueError(
            "Expected embeddings with shape (number_of_texts, 50)."
        )
    matrix: FloatArray = np.empty(
        (len(texts), len(FEATURE_NAMES)), dtype=np.float32
    )
    for index, text in enumerate(texts):
        values: dict[str, float] = calculate(
            text, resources, None if means is None else means[index]
        )
        matrix[index] = list(values.values())
    return matrix
