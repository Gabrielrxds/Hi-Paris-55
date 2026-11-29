"""Keep original arousal inputs and route the 33 native-language scores."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

import joblib
import numpy as np
import pandas as pd
from numpy.typing import NDArray

from features_minimal import FEATURE_NAMES, Resources, load_resources
from features_minimal.emotion_transfer import EmotionEncoder
from features_minimal.french_emotion import FrenchEmotionEncoder
from features_minimal.nrc import calculate as calculate_nrc
from features_minimal.yelp_transfer import FrenchYelpEncoder, YelpEncoder
from pipeline.common import ROOT, read_json

NAMES247: tuple[str, ...] = tuple(read_json(ROOT / "config/features247.json"))
NRC_NAMES: tuple[str, ...] = tuple(
    name for name in FEATURE_NAMES if name.startswith(("nrc_", "ctx_"))
)
SOURCES: dict[str, str] = {
    "uk_commons": "en",
    "us_congress": "en",
    "assemblee": "fr",
    "senat": "fr",
}


def languages(frame: pd.DataFrame, language: str | None) -> NDArray[np.str_]:
    """Resolve language from an explicit option, a column or parliamentary source.

    Args:
        frame: Input observations.
        language: Optional language for a monolingual corpus.

    Returns:
        Aligned array containing only en or fr.

    Raises:
        ValueError: If provenance is missing, conflicting or unsupported.
    """
    declared: pd.Series
    if language is not None:
        declared = pd.Series(language, index=frame.index)
        if "language" in frame and not frame.language.eq(language).all():
            raise ValueError("Explicit language conflicts with language column.")
        if "source" in frame:
            known: pd.Series = frame.source.map(SOURCES)
            if (known.notna() & known.ne(language)).any():
                raise ValueError("Explicit language conflicts with source.")
    elif "language" in frame:
        declared = frame.language
        if "source" in frame:
            known = frame.source.map(SOURCES)
            if (known.notna() & known.ne(declared)).any():
                raise ValueError("Language column conflicts with source.")
    elif "source" in frame:
        declared = frame.source.map(SOURCES)
    else:
        raise ValueError("Specify --language en/fr or provide language/source.")
    if not declared.isin(("en", "fr")).all():
        raise ValueError("Unsupported or missing language provenance.")
    return cast(NDArray[np.str_], declared.to_numpy(dtype=str))


def validate(frame: pd.DataFrame) -> None:
    """Reject incomplete base features, missing texts and invalid identifiers.

    Args:
        frame: Original 214-feature observations.

    Raises:
        ValueError: If required data are missing, duplicated or nonfinite.
    """
    required: set[str] = {"id", "clean_text", *FEATURE_NAMES}
    if not required.issubset(frame.columns) or frame.columns.duplicated().any():
        raise ValueError("Expected id, clean_text and the 214 original features.")
    if frame.id.isna().any() or frame.id.duplicated().any():
        raise ValueError("Missing or duplicate identifiers.")
    if not frame.clean_text.map(lambda text: isinstance(text, str)).all():
        raise ValueError("clean_text must contain strings, including empty strings.")
    if not np.isfinite(frame[list(FEATURE_NAMES)].to_numpy(np.float64)).all():
        raise ValueError("Base features must be finite numeric values.")


@dataclass
class Augmenter:
    """Hold the four frozen encoders and English lemma-enriched NRC resources."""

    go_en: EmotionEncoder
    go_fr: FrenchEmotionEncoder
    yelp_en: YelpEncoder
    yelp_fr: FrenchYelpEncoder
    resources: Resources

    @classmethod
    def load(cls, directory: Path) -> Augmenter:
        """Load trusted local encoders without fitting on inference observations.

        Args:
            directory: Model directory containing encoders/.

        Returns:
            Ready-to-use feature generator.

        Raises:
            OSError: If required encoders or resources cannot be read.
            ValueError: If stored label order differs from the frozen schema.
        """
        values: list[Any] = [
            joblib.load(directory / "encoders" / f"{name}.joblib")
            for name in ("go_en", "go_fr", "yelp_en", "yelp_fr")
        ]
        result: Augmenter = cls(
            values[0],
            values[1],
            values[2],
            values[3],
            load_resources(precomputed_embeddings=True),
        )
        if result.go_en.feature_names("probabilities") != NAMES247[214:242]:
            raise ValueError("Unexpected GoEmotions category order.")
        if result.go_fr.labels != result.go_en.labels:
            raise ValueError("French and English emotion categories differ.")
        if result.yelp_en.labels != result.yelp_fr.labels:
            raise ValueError("French and English Yelp classes differ.")
        return result

    def transform(
        self,
        frame: pd.DataFrame,
        language: str | None = None,
        enrich_english: bool = True,
    ) -> pd.DataFrame:
        """Build valence inputs while leaving the caller's arousal frame intact.

        Args:
            frame: Original 214 features and native clean_text.
            language: Explicit monolingual language, otherwise per-row routing.
            enrich_english: Refresh English NRC; disable for FR-compatible training
                on English EmoBank while retaining English teacher scores.

        Returns:
            Metadata, compatible 214 features and 33 freshly computed scores.

        Raises:
            ValueError: If inputs, languages or output scores are invalid.
        """
        validate(frame)
        routed: NDArray[np.str_] = languages(frame, language)
        result: pd.DataFrame = frame.drop(
            columns=[name for name in NAMES247[214:] if name in frame]
        ).copy()
        scores: NDArray[np.float32] = np.empty((len(frame), 33), np.float32)
        for selected in ("en", "fr"):
            mask: NDArray[np.bool_] = routed == selected
            if not mask.any():
                continue
            texts: list[str] = frame.loc[mask, "clean_text"].tolist()
            go: Any = self.go_en if selected == "en" else self.go_fr
            yelp: Any = self.yelp_en if selected == "en" else self.yelp_fr
            scores[mask, :28] = go.transform(texts, language=selected)
            scores[mask, 28:] = yelp.transform(texts, language=selected)
            if selected == "en" and enrich_english:
                refreshed: pd.DataFrame = pd.DataFrame(
                    [
                        calculate_nrc(
                            text,
                            self.resources.lexicon,
                            self.resources.english["negation"],
                            self.resources.english["intensifier"],
                        )
                        for text in texts
                    ],
                    dtype="float32",
                )
                result.loc[mask, list(NRC_NAMES)] = refreshed[
                    list(NRC_NAMES)
                ].to_numpy()
        if not np.isfinite(scores).all():
            raise ValueError("Nonfinite auxiliary scores.")
        return pd.concat(
            (
                result.reset_index(drop=True),
                pd.DataFrame(scores, columns=NAMES247[214:]),
            ),
            axis=1,
        )
