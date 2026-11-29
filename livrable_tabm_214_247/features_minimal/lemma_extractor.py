"""Prepare the existing 214-feature extractor for dictionary-enriched NRC."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from .extractor import Resources
from .nrc_lemma import LOOKUP_PATH, enrich_lexicon, load_fallbacks


def enrich_resources(
    resources: Resources, lookup_path: Path = LOOKUP_PATH
) -> Resources:
    """Prepare NRC enrichment once before using the unchanged 214-feature extractor.

    Args:
        resources: Existing loaded extractor resources, including GloVe or the
            configuration for externally supplied document embeddings.
        lookup_path: Pinned compressed English lookup dictionary.

    Returns:
        New resources with an expanded NRC dictionary. Original resources,
        embeddings and cue lists are preserved. Call the existing ``calculate``
        function with the returned resources for each English text.

    Raises:
        OSError: If the dictionary cannot be read.
        ValueError: If dictionary compilation fails.
    """
    return replace(
        resources,
        lexicon=enrich_lexicon(
            resources.lexicon, load_fallbacks(resources.lexicon, lookup_path)
        ),
    )
