"""Read frozen lexical cue lists."""

from __future__ import annotations

import json
from pathlib import Path
from typing import TypeAlias

CueLists: TypeAlias = dict[str, frozenset[str]]


def load_cues(path: Path) -> CueLists:
    """Load immutable cue sets from a local JSON object.

    Args:
        path: JSON file mapping family names to lists of strings.

    Returns:
        Cue sets indexed by family.

    Raises:
        OSError: If the file cannot be read.
        ValueError: If JSON syntax or cue types are invalid.
    """
    payload: object = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("Expected an object of cue families.")
    cues: CueLists = {}
    for family, words in payload.items():
        if (
            not isinstance(family, str)
            or not isinstance(words, list)
            or not all(isinstance(word, str) for word in words)
        ):
            raise ValueError(
                "Expected string family names and lists of strings."
            )
        cues[family] = frozenset(words)
    return cues
