"""Frozen native structural and cue features."""

from __future__ import annotations

import math
import re
from collections import Counter

import numpy as np
from numpy.typing import NDArray

from .cues import CueLists
from .english import WORD_PATTERN, segments_for, words_for

PUNCTUATION: str = ".,!?;:()[]{}-–—«»\"'…"


def sentence_features(text: str) -> dict[str, float]:
    """Calculate sentence flags and length skew with explicit numerical rules.

    Args:
        text: Unmodified English speech.

    Returns:
        Three sentence features rounded to float32.
    """
    segments: list[str] = segments_for(text)
    lengths: NDArray[np.float64] = np.asarray(
        [len(words_for(part)) for part in segments], dtype=np.float64
    )
    deviation: float = float(lengths.std())
    skew: float = (
        float(np.mean(((lengths - lengths.mean()) / deviation) ** 3))
        if len(lengths) >= 3 and deviation > 1e-12
        else 0.0
    )
    return {
        "native_question_sentence_fraction": float(
            np.float32(sum("?" in part for part in segments) / len(segments))
        ),
        "native_exclamation_sentence_fraction": float(
            np.float32(sum("!" in part for part in segments) / len(segments))
        ),
        "native_sentence_length_skew": float(np.float32(skew)),
    }


def calculate(
    text: str,
    cues: CueLists,
) -> dict[str, float]:
    """Recalculate the 37 native features using explicit inferred resources.

    Args:
        text: Unmodified English challenge text.
        cues: Fifteen native lexical cue families.

    Returns:
        Thirty-seven native feature values stored as float32.
    """
    original: list[str] = re.findall(WORD_PATTERN, text)
    words: list[str] = words_for(text)
    counts: Counter[str] = Counter(words)
    n: int = max(len(words), 1)
    nc: int = max(len(text), 1)
    output: dict[str, float] = {
        f"native_{family}_density": sum(counts[word] for word in values) / n
        for family, values in cues.items()
    }
    cue_presence: dict[str, frozenset[str]] = {
        "applause": frozenset({"applause", "applaudissements"}),
        "laughter": frozenset({"laughter", "rires", "hilarite", "hilarité"}),
        "interruption": frozenset(
            {"interruption", "interruptions", "interrompu", "heckling"}
        ),
    }
    output.update(
        {
            f"native_{family}_cue": float(
                any(word in counts for word in values)
            )
            for family, values in cue_presence.items()
        }
    )
    pairs: list[tuple[str, str]] = list(zip(words, words[1:]))
    output.update(
        {
            "native_bracketed_stage_density": len(
                re.findall(r"\[[^\]\n]{1,100}\]|\([^\)\n]{1,100}\)", text)
            )
            / n,
            "native_square_bracket_density": sum(char in "[]" for char in text)
            / nc,
            "native_quote_character_fraction": sum(
                char in '"«»“”' for char in text
            )
            / nc,
            "native_nonascii_character_fraction": sum(
                ord(char) > 127 for char in text
            )
            / nc,
            "native_digit_character_fraction": sum(
                char.isdigit() for char in text
            )
            / nc,
            "native_long_word_fraction": sum(len(word) > 9 for word in words)
            / n,
            "native_titlecase_word_fraction": sum(
                word.istitle() for word in original
            )
            / n,
            "native_word_bigram_repetition": (
                (len(pairs) - len(set(pairs))) / len(pairs)
                if len(words) >= 3
                else 0.0
            ),
            "native_char_punctuation_fraction": sum(
                char in PUNCTUATION for char in text
            )
            / nc,
            "native_end_question": float(text.rstrip().endswith("?")),
            "native_end_exclamation": float(text.rstrip().endswith("!")),
        }
    )
    punctuation_counts: Counter[str] = Counter(
        char for char in text if char in PUNCTUATION
    )
    total: int = sum(punctuation_counts.values())
    output["native_punctuation_entropy"] = (
        -sum(
            (value / total) * math.log(value / total)
            for value in punctuation_counts.values()
        )
        / math.log(len(punctuation_counts))
        if len(punctuation_counts) > 1
        else 0.0
    )
    for label, mark in (("question", "?"), ("exclamation", "!")):
        positions: list[int] = [
            i for i, char in enumerate(text) if char == mark
        ]
        output[f"native_{label}_first_quarter"] = sum(
            i < len(text) * 0.25 for i in positions
        ) / max(len(positions), 1)
        output[f"native_{label}_last_quarter"] = sum(
            i >= len(text) * 0.75 for i in positions
        ) / max(len(positions), 1)
    output.update(sentence_features(text))
    return {name: float(np.float32(value)) for name, value in output.items()}
