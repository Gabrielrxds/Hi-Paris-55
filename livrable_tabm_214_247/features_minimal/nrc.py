"""Frozen NRC VAD statistics and contextual features."""

from __future__ import annotations

import math
import re
from itertools import groupby
from pathlib import Path
from typing import TypeAlias

import numpy as np
from numpy.typing import NDArray

from .surface import TOKEN_PATTERN

Scores: TypeAlias = NDArray[np.float32]
Lexicon: TypeAlias = dict[str, tuple[float, float, float]]


def quantile(values: Scores, probability: float) -> float:
    """Interpolate deciles with the operation order selected on calibration
    data.

    Args:
        values: Nonempty scores in the selected computation precision.
        probability: A decile probability, such as 0.1 or 0.9.

    Returns:
        Linearly interpolated decile using float64 arithmetic on score
            endpoints.

    Raises:
        ValueError: If values are empty or probability is not a decile.
    """
    decile: int = round(probability * 10)
    if (
        not len(values)
        or not 0 <= decile <= 10
        or abs(probability - decile / 10) > 1e-12
    ):
        raise ValueError("Expected nonempty values and a decile probability.")
    index: float = (len(values) - 1) / 10 * decile
    lower: int = math.floor(index)
    upper: int = min(lower + 1, len(values) - 1)
    partitioned: Scores = np.partition(values, (lower, upper))
    left: float = float(partitioned[lower])
    right: float = float(partitioned[upper])
    return left + (right - left) * (index - lower)


def load_lexicon(path: Path) -> Lexicon:
    """Read a tab-separated NRC VAD file without executing external code.

    Args:
        path: Local NRC VAD text file.

    Returns:
        Lowercase terms mapped to valence, arousal and dominance scores.

    Raises:
        OSError: If the file cannot be read.
        ValueError: If a nonheader row is malformed or contains
            nonfinite scores.
    """
    lexicon: Lexicon = {}
    with path.open(encoding="utf-8-sig") as source:
        for line in source:
            columns: list[str] = line.rstrip("\r\n").split("\t")
            if not line.strip() or columns[1:] == [
                "valence",
                "arousal",
                "dominance",
            ]:
                continue
            if len(columns) != 4:
                raise ValueError(
                    "Expected a term and three tab-separated scores."
                )
            values: tuple[float, float, float] = (
                float(columns[1]),
                float(columns[2]),
                float(columns[3]),
            )
            if not all(math.isfinite(value) for value in values):
                raise ValueError("Nonfinite NRC score.")
            lexicon[columns[0].lower()] = values
    return lexicon


def lexical_statistics(matched: Scores, word_count: int) -> dict[str, float]:
    """Calculate the 32 NRC statistics before final float32 storage.

    Args:
        matched: Recognized token scores, including repeated tokens,
            shape (n, 3).
        word_count: Number of recognized word tokens, independent of NRC
            coverage.

    Returns:
        Documented NRC feature values in their computation precision.
    """
    n: int = len(matched)
    output: dict[str, float] = {
        "nrc_hit_count_log": math.log1p(n),
        "nrc_word_coverage": n / max(word_count, 1),
    }
    for i, axis in enumerate("VAD"):
        values: Scores = matched[:, i]
        prefix: str = f"nrc_{axis}_"
        output[prefix + "mean"] = float(values.mean()) if n else 0.5
        output[prefix + "std"] = float(values.std()) if n else 0.0
        output[prefix + "min"] = float(values.min()) if n else 0.5
        output[prefix + "max"] = float(values.max()) if n else 0.5
        output[prefix + "median"] = float(np.median(values)) if n else 0.5
        output[prefix + "q10"] = quantile(values, 0.1) if n else 0.5
        output[prefix + "q90"] = quantile(values, 0.9) if n else 0.5
        output[prefix + "fraction_below_040"] = float(
            np.count_nonzero(values < 0.4)
        ) / max(n, 1)
        output[prefix + "fraction_above_060"] = float(
            np.count_nonzero(values > 0.6)
        ) / max(n, 1)
        output[prefix + "mean_abs_neutral"] = (
            float(np.abs(values - 0.5).mean()) if n else 0.0
        )
    return output


def following_scope(
    tokens: list[str], cues: frozenset[str], width: int
) -> NDArray[np.bool_]:
    """Mark the union of fixed-width token windows following cue occurrences.

    Args:
        tokens: All lowercase tokens, including punctuation.
        cues: Cue words whose following positions should be marked.
        width: Number of following positions per occurrence.

    Returns:
        Boolean mask that counts overlapping windows only once.
    """
    scope: NDArray[np.bool_] = np.zeros(len(tokens), dtype=bool)
    for i, token in enumerate(tokens):
        if token in cues:
            scope[i + 1 : i + 1 + width] = True
    return scope


def contextual_statistics(
    tokens: list[str],
    scores: Scores,
    negations: frozenset[str],
    intensifiers: frozenset[str],
) -> dict[str, float]:
    """Calculate the 28 documented contextual features using candidate cue
    sets.

    Args:
        tokens: Lowercase tokens including unmatched words and punctuation.
        scores: Position-aligned VAD triples; unmatched tokens contain NaNs.
        negations: Candidate negation cue list.
        intensifiers: Candidate intensifier cue list.

    Returns:
        Contextual values before float32 storage. Cue-list completeness
            is unknown.
    """
    hit: NDArray[np.bool_] = np.isfinite(scores[:, 0])
    matched: Scores = scores[hit]
    n: int = len(matched)
    denominator: int = max(n, 1)
    v: Scores = matched[:, 0]
    a: Scores = matched[:, 1]
    positive: NDArray[np.bool_] = v > 0.6
    negative: NDArray[np.bool_] = v < 0.4
    intense: NDArray[np.bool_] = a > 0.6
    values: dict[str, float] = {
        "negative_high_arousal_fraction": float(
            np.count_nonzero(negative & intense)
        )
        / denominator,
        "positive_high_arousal_fraction": float(
            np.count_nonzero(positive & intense)
        )
        / denominator,
        "extreme_negative_fraction": float(np.count_nonzero(v < 0.3))
        / denominator,
        "extreme_positive_fraction": float(np.count_nonzero(v > 0.7))
        / denominator,
        "high_arousal_fraction": float(np.count_nonzero(intense))
        / denominator,
        "valence_std_high_arousal": (
            float(v[intense].std()) if np.any(intense) else 0.0
        ),
        "arousal_mean_negative": (
            float(a[negative].mean()) if np.any(negative) else 0.5
        ),
        "arousal_mean_positive": (
            float(a[positive].mean()) if np.any(positive) else 0.5
        ),
        "valence_abs_neutral_q90": (
            quantile(np.abs(v - 0.5), 0.9) if n else 0.0
        ),
        "arousal_abs_neutral_q90": (
            quantile(np.abs(a - 0.5), 0.9) if n else 0.0
        ),
        "lexical_emotional_magnitude_mean": (
            float(np.sqrt((v - 0.5) ** 2 + (a - 0.5) ** 2).mean())
            if n
            else 0.0
        ),
        "valence_abs_adjacent_change": (
            float(np.abs(np.diff(v)).mean()) if n >= 2 else 0.0
        ),
        "arousal_abs_adjacent_change": (
            float(np.abs(np.diff(a)).mean()) if n >= 2 else 0.0
        ),
    }
    emotional: NDArray[np.bool_] = hit & (np.abs(scores[:, 0] - 0.5) > 0.1)
    runs: list[int] = [
        sum(1 for _ in run) for active, run in groupby(emotional) if active
    ]
    values["emotional_run_mean"] = float(np.mean(runs)) if runs else 0.0
    values["emotional_run_max"] = float(max(runs, default=0))
    width: int = max(len(tokens) // 3, 1)
    values["emotional_word_density_first_third"] = float(
        np.count_nonzero(emotional[:width])
    ) / max(len(emotional[:width]), 1)
    values["emotional_word_density_last_third"] = float(
        np.count_nonzero(emotional[-width:])
    ) / max(len(emotional[-width:]), 1)
    values["emotional_first_last_gap"] = (
        values["emotional_word_density_last_third"]
        - values["emotional_word_density_first_third"]
    )
    negation_mask: NDArray[np.bool_] = following_scope(tokens, negations, 4)[
        hit
    ]
    values["negation_scope_hit_fraction"] = (
        float(np.count_nonzero(negation_mask)) / denominator
    )
    values["negation_scope_positive_fraction"] = (
        float(np.count_nonzero(negation_mask & positive)) / denominator
    )
    values["negation_scope_negative_fraction"] = (
        float(np.count_nonzero(negation_mask & negative)) / denominator
    )
    values["negation_scope_valence_mean"] = (
        float(v[negation_mask].mean()) if np.any(negation_mask) else 0.5
    )
    values["negation_scope_arousal_mean"] = (
        float(a[negation_mask].mean()) if np.any(negation_mask) else 0.5
    )
    intensifier_mask: NDArray[np.bool_] = following_scope(
        tokens, intensifiers, 3
    )[hit]
    values["intensifier_scope_hit_fraction"] = (
        float(np.count_nonzero(intensifier_mask)) / denominator
    )
    values["intensifier_scope_magnitude_mean"] = (
        float(np.abs(v[intensifier_mask] - 0.5).mean())
        if np.any(intensifier_mask)
        else 0.0
    )
    before: NDArray[np.bool_] = np.zeros(len(tokens), dtype=bool)
    after: NDArray[np.bool_] = np.zeros(len(tokens), dtype=bool)
    for i, token in enumerate(tokens):
        if token == "!":
            before[max(0, i - 5) : i] = True
        if token == "?":
            after[i + 1 : i + 6] = True
    values["before_exclamation_arousal_mean"] = (
        float(scores[before & hit, 1].mean()) if np.any(before & hit) else 0.5
    )
    values["after_question_valence_mean"] = (
        float(scores[after & hit, 0].mean()) if np.any(after & hit) else 0.5
    )
    adjacent: NDArray[np.bool_] = hit[:-1] & hit[1:]
    opposite: NDArray[np.bool_] = (
        (scores[:-1, 0] < 0.4) & (scores[1:, 0] > 0.6)
    ) | ((scores[:-1, 0] > 0.6) & (scores[1:, 0] < 0.4))
    values["mixed_valence_local_fraction"] = float(
        np.count_nonzero(adjacent & opposite)
    ) / max(int(np.count_nonzero(adjacent)), 1)
    return {f"ctx_{name}": value for name, value in values.items()}


def calculate(
    text: str,
    lexicon: Lexicon,
    negations: frozenset[str],
    intensifiers: frozenset[str],
) -> dict[str, float]:
    """Calculate 32 NRC and 28 contextual features with frozen rules.

    Args:
        text: Unmodified English text.
        lexicon: Raw NRC VAD 2.1 ratings in [-1, 1].
        negations: Recovered English negation cues.
        intensifiers: Recovered English intensifier cues.

    Returns:
        Sixty float32 values, with VAD scores normalized to [0, 1].
    """
    tokens: list[str] = re.findall(TOKEN_PATTERN, text.lower())
    triples: list[tuple[float, float, float]] = [
        lexicon.get(token, (math.nan, math.nan, math.nan)) for token in tokens
    ]
    position: int = 0
    while position < len(tokens):
        matched_width: int = 1
        for width in range(min(3, len(tokens) - position), 1, -1):
            phrase: str = " ".join(tokens[position : position + width])
            if phrase in lexicon:
                triples[position : position + width] = [
                    lexicon[phrase]
                ] * width
                matched_width = width
                break
        position += matched_width
    scores: Scores = np.asarray(triples, dtype=np.float32).reshape(-1, 3)
    scores = (scores + np.float32(1.0)) / np.float32(2.0)
    hit: NDArray[np.bool_] = np.isfinite(scores[:, 0])
    word_count: int = sum(
        any(char.isalpha() for char in token) for token in tokens
    )
    output: dict[str, float] = lexical_statistics(scores[hit], word_count)
    output.update(
        contextual_statistics(tokens, scores, negations, intensifiers)
    )
    return {name: float(np.float32(value)) for name, value in output.items()}
