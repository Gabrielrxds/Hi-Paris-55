"""Default 214-feature pipeline with versioned, dictionary-enriched NRC."""

from __future__ import annotations

import hashlib
from collections.abc import Iterable
from pathlib import Path

from .extractor import FEATURE_NAMES, Resources
from .extractor import load_resources as load_original_resources
from .lemma_extractor import enrich_resources
from .nrc_lemma import RESOURCE_ROOT

FEATURE_VERSION: str = "nrc_lemma_214_v1"


def load_resources(
    texts: Iterable[str] = (),
    *,
    glove_path: Path | None = None,
    precomputed_embeddings: bool = False,
) -> Resources:
    """Load GloVe and compile NRC fallback forms once for the whole corpus.

    Args:
        texts: English texts used to select the GloVe vocabulary.
        glove_path: Optional replacement for the bundled GloVe file.
        precomputed_embeddings: Skip GloVe loading when document means exist.

    Returns:
        Resources for the selected 214-feature variant, with unchanged cue lists.

    Raises:
        OSError: If a required resource cannot be read.
        ValueError: If a resource is malformed.
        TypeError: If a corpus item is not a string.
    """
    return enrich_resources(
        load_original_resources(
            texts,
            glove_path=glove_path,
            precomputed_embeddings=precomputed_embeddings,
        )
    )


def feature_contract() -> dict[str, object]:
    """Fingerprint the selected schema and all NRC computation dependencies.

    Returns:
        JSON-compatible contract stored with extracted data and trained models.

    Raises:
        OSError: If a dependency cannot be read.
    """
    package: Path = RESOURCE_ROOT.parent
    paths: tuple[Path, ...] = (
        package / "feature_names.json",
        package / "extractor.py",
        package / "nrc.py",
        package / "nrc_lemma.py",
        package / "lemma_extractor.py",
        package / "pipeline.py",
        package / "surface.py",
        RESOURCE_ROOT / "NRC-VAD-v2.1-official.txt",
        RESOURCE_ROOT / "en_lemma_lookup.json.gz",
        RESOURCE_ROOT / "en_cue_lists.json",
    )
    return {
        "version": FEATURE_VERSION,
        "features": list(FEATURE_NAMES),
        "nrc_language": "en",
        "sha256": {
            str(path.relative_to(package)): hashlib.sha256(
                path.read_bytes()
            ).hexdigest()
            for path in paths
        },
    }
