"""Reconstruct the retained English teachers and French distillation students."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from numpy.typing import NDArray

from features_minimal.emotion_transfer import EmotionEncoder
from features_minimal.french_emotion import FrenchEmotionEncoder
from features_minimal.yelp_transfer import FrenchYelpEncoder, YelpEncoder
from pipeline.common import ROOT, file_hash, training_data, write_json


def source_weights(sources: pd.Series) -> NDArray[np.float64]:
    """Balance each parallel source equally with mean-one observation weights.

    Args:
        sources: Europarl/XED source for each fitting pair.

    Returns:
        Aligned positive float64 fitting weights.
    """
    counts: pd.Series = sources.value_counts()
    return np.asarray(
        [len(sources) / (len(counts) * counts[source]) for source in sources],
        dtype=np.float64,
    )


def train_auxiliary(directory: Path, stage: str) -> None:
    """Fit selected auxiliary models using only bundled fitting subsets.

    Args:
        directory: Destination model directory, separate from supplied weights.
        stage: all, go-en, yelp-en, go-fr or yelp-fr.

    Raises:
        OSError: If prepared data or required English teachers are unavailable.
        ValueError: If prepared labels are invalid.
    """
    output: Path = directory / "encoders"
    output.mkdir(parents=True, exist_ok=True)
    names: tuple[str, ...] = tuple(
        (ROOT / "config/emotions.txt").read_text(encoding="utf-8").splitlines()
    )
    steps: tuple[str, ...] = (
        ("go-en", "yelp-en", "go-fr", "yelp-fr") if stage == "all" else (stage,)
    )
    for selected in steps:
        encoder: Any
        if selected == "go-en":
            frame: pd.DataFrame = training_data("goemotions.parquet")
            fitting: pd.DataFrame = frame.loc[frame.split.eq("train")]
            labels: NDArray[np.int8] = np.zeros((len(fitting), 28), np.int8)
            for row, value in enumerate(fitting.labels):
                labels[row, list(map(int, value.split(",")))] = 1
            encoder = EmotionEncoder.fit(fitting.text.tolist(), labels, names)
        elif selected == "yelp-en":
            frame = training_data("yelp.parquet")
            fitting = frame.loc[frame.split.eq("train")]
            encoder = YelpEncoder.fit(
                fitting.text.tolist(), fitting.label.to_numpy(np.int64)
            )
        else:
            frame = training_data("parallel_fr_en.parquet")
            fitting = frame.loc[frame.split.isin(("train", "dev"))]
            texts: list[str] = fitting.fr.tolist()
            english: list[str] = fitting.en.tolist()
            weights: NDArray[np.float64] = source_weights(fitting.source)
            if selected == "go-fr":
                teacher: EmotionEncoder = joblib.load(output / "go_en.joblib")
                encoder = FrenchEmotionEncoder.fit(
                    texts,
                    teacher.transform(english, "margins", language="en"),
                    teacher.labels,
                    "logits",
                    0.1,
                    weights,
                )
            else:
                yelp: YelpEncoder = joblib.load(output / "yelp_en.joblib")
                encoder = FrenchYelpEncoder.fit(
                    texts,
                    yelp.transform(english, language="en"),
                    weights,
                    alpha=1.0,
                )
        destination: Path = output / f"{selected.replace('-', '_')}.joblib"
        joblib.dump(encoder, destination, compress=3)
        write_json(
            destination.with_suffix(".json"),
            {
                "stage": selected,
                "fitting_rows": len(fitting),
                "sha256": file_hash(destination),
            },
        )
        print(f"Fitted {selected}: {len(fitting):,} rows", flush=True)
