"""Frozen English cue densities and sentence features."""

from __future__ import annotations

import re
from collections import Counter

import numpy as np

from .cues import CueLists

WORD_PATTERN: str = r"[^\W\d_]+(?:['’\-][^\W\d_]+)*"


def words_for(text: str) -> list[str]:
    """Extract the casefolded English words used by the documented cue
    counters.

    Args:
        text: Unmodified English challenge text.

    Returns:
        Words including internal apostrophes and hyphens, in their
            original order.
    """
    return re.findall(WORD_PATTERN, text.casefold())


def segments_for(text: str) -> list[str]:
    """Split on whitespace after sentence marks and on line breaks.

    Args:
        text: Unmodified English text.

    Returns:
        Nonempty segments, or one empty segment for empty input.
    """
    pieces: list[str] = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [part for part in pieces if part.strip()] or [""]


def calculate(text: str, cues: CueLists) -> dict[str, float]:
    """Calculate all 38 features from explicit cue sets and segmentation rules.

    Args:
        text: Unmodified English speech.
        cues: Cue sets indexed by their density feature stem.

    Returns:
        Thirty-eight reconstructed feature values stored as float32.

    Raises:
        KeyError: If a required cue family is missing.
    """
    words: list[str] = words_for(text)
    counts: Counter[str] = Counter(words)
    denominator: int = max(len(words), 1)
    cue_counts: dict[str, int] = {
        family: sum(counts[word] for word in cue_set)
        for family, cue_set in cues.items()
    }
    output: dict[str, float] = {
        f"en_{family}_density": count / denominator
        for family, count in cue_counts.items()
    }
    width: int = max(len(words) // 3, 1)
    for family, prefix in (("negation", "negation"), ("hedging", "hedge")):
        for name, part in (("first", words[:width]), ("last", words[-width:])):
            output[f"en_{prefix}_{name}_third"] = sum(
                word in cues[family] for word in part
            ) / max(len(part), 1)
    segments: list[str] = segments_for(text)
    for label, mark in (("question", "?"), ("exclamation", "!")):
        output[f"en_{label}_sentence_fraction"] = sum(
            mark in segment for segment in segments
        ) / len(segments)
        positions: list[int] = [
            i for i, char in enumerate(text) if char == mark
        ]
        output[f"en_{label}_last_quarter"] = sum(
            i >= len(text) * 0.75 for i in positions
        ) / max(len(positions), 1)
    pairs: list[tuple[str, str]] = list(zip(words, words[1:]))
    output["en_word_bigram_repetition"] = (
        (len(pairs) - len(set(pairs))) / len(pairs) if len(words) >= 3 else 0.0
    )
    output["en_negative_positive_frame_ratio"] = (
        cue_counts["negative_frame"] + 1
    ) / (cue_counts["positive_frame"] + cue_counts["negative_frame"] + 2)
    return {
        feature: float(np.float32(value)) for feature, value in output.items()
    }
