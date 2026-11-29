"""Dictionary-only English NRC enrichment with exact-match precedence."""

from __future__ import annotations

import gzip
import json
from collections.abc import Mapping
from pathlib import Path

import numpy as np

from .nrc import Lexicon

RESOURCE_ROOT: Path = Path(__file__).resolve().parent / "resources"
LOOKUP_PATH: Path = RESOURCE_ROOT / "en_lemma_lookup.json.gz"
OVERRIDES: dict[str, str] = {"does": "do"}
STATISTICS: tuple[str, ...] = (
    "mean",
    "std",
    "fraction_below_040",
    "fraction_above_060",
)
FEATURE_NAMES: tuple[str, ...] = (
    "lemma_nrc_hit_log_gain",
    "lemma_nrc_word_coverage_gain",
    *(f"lemma_nrc_{axis}_{statistic}" for axis in "VAD" for statistic in STATISTICS),
)


def load_fallbacks(lexicon: Lexicon, path: Path = LOOKUP_PATH) -> dict[str, str]:
    """Compile unknown single-word forms whose dictionary lemma has NRC scores.

    Args:
        lexicon: Original unmodified NRC ratings.
        path: Gzip-compressed pinned English lookup dictionary.

    Returns:
        Missing lowercase forms mapped to existing NRC lemmas. Exact words
        and phrases always retain their original scores. The explicit English
        auxiliary exception prevents the lookup's erroneous ``does -> doe``.

    Raises:
        OSError: If the resource cannot be read.
        ValueError: If the dictionary has an invalid schema.
    """
    payload: object = json.loads(gzip.decompress(path.read_bytes()))
    if not isinstance(payload, dict) or not all(
        isinstance(key, str) and isinstance(value, str)
        for key, value in payload.items()
    ):
        raise ValueError("Expected a string-to-string English lemma dictionary.")
    lookup: dict[str, str] = dict(payload)
    lookup.update(OVERRIDES)
    return {
        form: lemma
        for form, lemma in lookup.items()
        if form.isalpha()
        and form == form.lower()
        and form not in lexicon
        and lemma in lexicon
    }


def enrich_lexicon(lexicon: Lexicon, fallbacks: Mapping[str, str]) -> Lexicon:
    """Extend NRC once so the existing extractor needs no extra token pass.

    Args:
        lexicon: Original NRC scores, including multiword expressions.
        fallbacks: Missing single words mapped to known NRC lemmas.

    Returns:
        A new dictionary usable directly by ``nrc.calculate``. Tokenization,
        phrase precedence, normalization and contextual rules are unchanged.
        Runtime lookup remains amortized O(1) per candidate term.

    Raises:
        ValueError: If a fallback overwrites an original term or is invalid.
    """
    if any(
        form in lexicon or not form.isalpha() or lemma not in lexicon
        for form, lemma in fallbacks.items()
    ):
        raise ValueError("Fallbacks must add only unknown words with known lemmas.")
    enriched: Lexicon = lexicon.copy()
    enriched.update({form: lexicon[lemma] for form, lemma in fallbacks.items()})
    return enriched


def additional_features(
    baseline: Mapping[str, float], enriched: Mapping[str, float]
) -> dict[str, float]:
    """Build the fixed 14-column additive variant without another text pass.

    Args:
        baseline: Existing NRC feature values for the same English text.
        enriched: NRC features calculated with the extended dictionary.

    Returns:
        Two coverage gains and four enriched distribution statistics per axis.

    Raises:
        KeyError: If required NRC statistics are missing.
    """
    output: dict[str, float] = {
        "lemma_nrc_hit_log_gain": max(
            0.0, enriched["nrc_hit_count_log"] - baseline["nrc_hit_count_log"]
        ),
        "lemma_nrc_word_coverage_gain": max(
            0.0, enriched["nrc_word_coverage"] - baseline["nrc_word_coverage"]
        ),
    }
    output.update(
        {
            f"lemma_nrc_{axis}_{statistic}": enriched[f"nrc_{axis}_{statistic}"]
            for axis in "VAD"
            for statistic in STATISTICS
        }
    )
    return {name: float(np.float32(output[name])) for name in FEATURE_NAMES}
