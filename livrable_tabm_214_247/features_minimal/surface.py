"""Surface counts and punctuation features."""

from __future__ import annotations

import math
import re
from collections import Counter

import numpy as np
from numpy.typing import NDArray

TOKEN_PATTERN: str = r"[^\W\d_]+|\d+(?:[.,]\d+)?|\.{2,}|[^\w\s]"


def calculate(text: str) -> dict[str, float]:
    """Calculate the frozen surface features.

    Args:
        text: Unmodified challenge clean_text.

    Returns:
        Twenty-seven surface values stored as float32.
    """
    tokens: list[str] = re.findall(TOKEN_PATTERN, text)
    words: list[str] = [
        token for token in tokens if any(c.isalpha() for c in token)
    ]
    folded: list[str] = [word.casefold() for word in words]
    lengths: NDArray[np.float64] = np.asarray(
        [len(w) for w in words], dtype=float
    )
    frequencies: Counter[str] = Counter(folded)
    segments: list[str] = [
        part
        for part in re.split(r"[.!?]+|\n+", text)
        if re.search(r"[^\W\d_]", part)
    ] or [""]
    sentence_lengths: NDArray[np.float64] = np.asarray(
        [
            sum(
                any(c.isalpha() for c in t)
                for t in re.findall(TOKEN_PATTERN, s)
            )
            for s in segments
        ],
        dtype=float,
    )
    n: int = max(len(words), 1)
    nt: int = max(len(tokens), 1)
    output: dict[str, float] = {
        "log_n_characters": math.log1p(len(text)),
        "log_n_tokens": math.log1p(len(tokens)),
        "log_n_words": math.log1p(len(words)),
        "log_n_sentences": math.log1p(len(segments)),
        "mean_word_length": float(lengths.mean()) if len(lengths) else 0.0,
        "std_word_length": float(lengths.std()) if len(lengths) else 0.0,
        "median_word_length": (
            float(np.median(lengths)) if len(lengths) else 0.0
        ),
        "max_word_length": float(lengths.max()) if len(lengths) else 0.0,
        "mean_words_per_sentence": float(sentence_lengths.mean()),
        "std_words_per_sentence": float(sentence_lengths.std()),
        "type_token_ratio": len(frequencies) / n,
        "hapax_type_fraction": sum(v == 1 for v in frequencies.values())
        / max(len(frequencies), 1),
        "uppercase_word_fraction": sum(
            w.isupper() and len(w) > 1 for w in words
        )
        / n,
        "numeric_token_fraction": sum(
            any(c.isdigit() for c in t) for t in tokens
        )
        / nt,
        "question_present": float("?" in tokens),
        "exclamation_present": float("!" in tokens),
    }
    marks: dict[str, set[str]] = {
        "question": {"?"},
        "exclamation": {"!"},
        "ellipsis": {"...", "..", "…"},
        "period": {"."},
        "comma": {","},
        "semicolon": {";"},
        "colon": {":"},
        "dash": {"-", "–", "—"},
        "quotation": {'"', "'", "«", "»", "“", "”", "‘", "’"},
        "parenthesis": {"(", ")", "[", "]"},
    }
    for name, characters in marks.items():
        output[f"{name}_density"] = (
            100 * sum(t in characters for t in tokens) / nt
        )
    output["repeated_punctuation_density"] = (
        100
        * sum(re.fullmatch(r"[!?]{2,}|\.{2,}", t) is not None for t in tokens)
        / nt
    )

    return {name: float(np.float32(value)) for name, value in output.items()}
