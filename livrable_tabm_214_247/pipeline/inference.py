"""Apply exactly the retained arousal and bilingual Yelp valence ensembles."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import torch
from numpy.typing import NDArray
from torch import Tensor, nn

from features_minimal import FEATURE_NAMES
from pipeline.common import file_hash, read_json
from pipeline.features import NAMES247, Augmenter, languages, validate
from pipeline.network import Configuration, create_model, predict

VALENCE: str = "valence_chunks_weighted_mean"
AROUSAL: str = "arousal_chunks_weighted_mean"


@dataclass(frozen=True)
class Member:
    """Hold one fitted network and its training-only normalization."""

    model: nn.Module
    mean: NDArray[np.float64]
    scale: NDArray[np.float64]
    target_mean: float
    target_scale: float

    def transform(self, values: NDArray[np.float64]) -> NDArray[np.float64]:
        """Predict on the original normalized annotation scale.

        Args:
            values: Numeric features in checkpoint order.

        Returns:
            Unclipped, finite float64 predictions.
        """
        inputs: Tensor = torch.tensor(
            (values - self.mean) / self.scale, dtype=torch.float32
        )
        return (
            predict(self.model, inputs).numpy().astype(np.float64) * self.target_scale
            + self.target_mean
        )


@dataclass
class Predictor:
    """Hold 15 original arousal models, six valence models and four encoders."""

    arousal: tuple[Member, ...]
    valence: dict[str, tuple[Member, ...]]
    augmenter: Augmenter

    @classmethod
    def load(cls, directory: Path) -> Predictor:
        """Validate checkpoint identity, completeness and preprocessing.

        Args:
            directory: Directory containing registry.json and relative artifacts.

        Returns:
            Complete inference pipeline.

        Raises:
            ValueError: If any identity, hash, shape or normalization is invalid.
            OSError: If an artifact cannot be read.
        """
        registry: list[dict[str, Any]] = read_json(directory / "registry.json")
        groups: dict[str, list[Member]] = {"arousal": [], "en": [], "fr": []}
        identities: set[tuple[str, str, int, int | None]] = set()
        expected: set[tuple[str, str, int, int | None]] = {
            ("arousal", "all", seed, fold) for seed in (42, 17, 73) for fold in range(5)
        } | {
            ("valence", language, seed, None)
            for language in ("en", "fr")
            for seed in (42, 17, 73)
        }
        for record in registry:
            identity: tuple[str, str, int, int | None] = (
                record["target"],
                record["language"],
                record["seed"],
                record["fold"],
            )
            if identity not in expected or identity in identities:
                raise ValueError("Unexpected or duplicate model identity.")
            identities.add(identity)
            path: Path = directory / record["path"]
            if file_hash(path) != record["sha256"]:
                raise ValueError(f"Checkpoint integrity failed: {path.name}")
            saved: dict[str, Any] = torch.load(
                path, map_location="cpu", weights_only=True
            )
            names: tuple[str, ...] = (
                FEATURE_NAMES if record["target"] == "arousal" else NAMES247
            )
            if (
                saved["features"] != list(names)
                or saved["target"] != record["target"]
                or saved["seed"] != record["seed"]
                or saved["configuration"] != record["configuration"]
            ):
                raise ValueError("Checkpoint schema or training identity differs.")
            mean: NDArray[np.float64] = np.asarray(saved["input_mean"], np.float64)
            scale: NDArray[np.float64] = np.asarray(saved["input_scale"], np.float64)
            if (
                mean.shape != (len(names),)
                or scale.shape != mean.shape
                or not np.isfinite([mean, scale]).all()
                or (scale <= 0).any()
                or not np.isfinite([saved["target_mean"], saved["target_scale"]]).all()
                or saved["target_scale"] <= 0
            ):
                raise ValueError("Invalid training normalization.")
            model: nn.Module = create_model(
                len(names), Configuration(**saved["configuration"]), saved["seed"]
            )
            model.load_state_dict(saved["state_dict"])
            group: str = (
                "arousal" if record["target"] == "arousal" else record["language"]
            )
            groups[group].append(
                Member(model, mean, scale, saved["target_mean"], saved["target_scale"])
            )
        if identities != expected:
            raise ValueError(
                "A complete ensemble requires 15 arousal + 6 valence models."
            )
        return cls(
            tuple(groups["arousal"]),
            {language: tuple(groups[language]) for language in ("en", "fr")},
            Augmenter.load(directory),
        )

    def transform(
        self, frame: pd.DataFrame, language: str | None = None
    ) -> pd.DataFrame:
        """Predict both axes using separate original and augmented input matrices.

        Args:
            frame: Native texts and original 214 challenge features.
            language: Optional explicit monolingual language.

        Returns:
            id and both submission columns in input order, without clipping.

        Raises:
            ValueError: If inputs or predictions are invalid.
        """
        validate(frame)
        routed: NDArray[np.str_] = languages(frame, language)
        original: NDArray[np.float64] = frame[list(FEATURE_NAMES)].to_numpy(np.float64)
        augmented: NDArray[np.float64] = self.augmenter.transform(frame, language)[
            list(NAMES247)
        ].to_numpy(np.float64)
        arousal: NDArray[np.float64] = np.zeros(len(frame), np.float64)
        for member in self.arousal:
            arousal += member.transform(original)
        arousal /= len(self.arousal)
        valence: NDArray[np.float64] = np.empty(len(frame), np.float64)
        for selected in ("en", "fr"):
            mask: NDArray[np.bool_] = routed == selected
            if mask.any():
                total: NDArray[np.float64] = np.zeros(int(mask.sum()), np.float64)
                for member in self.valence[selected]:
                    total += member.transform(augmented[mask])
                valence[mask] = total / len(self.valence[selected])
        if not np.isfinite([valence, arousal]).all():
            raise ValueError("Nonfinite final predictions.")
        return pd.DataFrame(
            {"id": frame.id.to_numpy(), VALENCE: valence, AROUSAL: arousal}
        )
