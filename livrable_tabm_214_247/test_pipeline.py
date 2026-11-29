"""Integration checks for language routing, feature preservation and inference."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from typing import Any

ROOT: Path = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "vendor"))

import numpy as np
import pandas as pd
import torch

from features_minimal import FEATURE_NAMES
from pipeline.features import NRC_NAMES, languages, validate
from pipeline.inference import AROUSAL, VALENCE, Predictor


class PipelineTests(unittest.TestCase):
    """Exercise the actual frozen encoders and all 21 networks on mixed texts."""

    frame: pd.DataFrame
    predictor: Predictor

    @classmethod
    def setUpClass(cls) -> None:
        """Load one shared set of local inference artifacts for the checks."""
        torch.set_num_threads(4)
        cls.frame = pd.read_parquet(ROOT / "examples/input214.parquet")
        cls.predictor = Predictor.load(ROOT / "models")

    def test_historical_predictions_and_batching(self) -> None:
        """Match both historical submission axes despite mixed batch boundaries."""
        expected: pd.DataFrame = pd.read_csv(
            ROOT / "examples/expected.csv", dtype={"id": str}
        )
        actual: pd.DataFrame = pd.concat(
            [
                self.predictor.transform(self.frame.iloc[start : start + 7])
                for start in range(0, len(self.frame), 7)
            ],
            ignore_index=True,
        )
        np.testing.assert_array_equal(actual.id, expected.id)
        np.testing.assert_allclose(
            actual[[VALENCE, AROUSAL]],
            expected[[VALENCE, AROUSAL]],
            atol=2e-7,
            rtol=0,
        )

    def test_feature_contracts(self) -> None:
        """Preserve original arousal inputs and the correct language-specific base."""
        before: pd.DataFrame = self.frame.copy(deep=True)
        after: pd.DataFrame = self.predictor.augmenter.transform(self.frame)
        pd.testing.assert_frame_equal(before, self.frame)
        routed: Any = languages(self.frame, None)
        stable: list[str] = [name for name in FEATURE_NAMES if name not in NRC_NAMES]
        np.testing.assert_array_equal(self.frame[stable], after[stable])
        np.testing.assert_array_equal(
            self.frame.loc[routed == "fr", list(FEATURE_NAMES)],
            after.loc[routed == "fr", list(FEATURE_NAMES)],
        )
        yelp: list[str] = [f"yelp_probability_star_{number}" for number in range(1, 6)]
        np.testing.assert_allclose(after[yelp].sum(axis=1), 1, atol=5e-7, rtol=0)

    def test_invalid_provenance(self) -> None:
        """Reject missing, unsupported and conflicting language declarations."""
        with self.assertRaises(ValueError):
            languages(pd.DataFrame({"source": ["unknown"]}), None)
        with self.assertRaises(ValueError):
            languages(pd.DataFrame({"source": ["assemblee"]}), "en")
        with self.assertRaises(ValueError):
            languages(pd.DataFrame({"language": ["de"]}), None)
        with self.assertRaises(ValueError):
            languages(
                pd.DataFrame({"language": ["fr"], "source": ["uk_commons"]}), None
            )

    def test_invalid_observations(self) -> None:
        """Reject duplicate identifiers and nonfinite base features before scoring."""
        with self.assertRaises(ValueError):
            validate(pd.concat([self.frame.iloc[:1]] * 2))
        invalid: pd.DataFrame = self.frame.iloc[:1].copy()
        invalid.loc[:, FEATURE_NAMES[0]] = np.inf
        with self.assertRaises(ValueError):
            validate(invalid)


if __name__ == "__main__":
    unittest.main()
