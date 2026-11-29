"""Distill the frozen English emotion axes into a sparse French regressor."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

import numpy as np
from numpy.typing import NDArray
from scipy.sparse import csr_matrix
from scipy.special import expit
from sklearn.linear_model import Ridge
from sklearn.pipeline import FeatureUnion

from features_minimal.emotion_transfer import make_vectorizer

FloatArray = NDArray[np.float32]
TargetSpace = Literal["scores", "logits"]


@dataclass
class FrenchEmotionEncoder:
    """Store French-only preprocessing and the same 28 English teacher axes."""

    vectorizer: FeatureUnion
    regressor: Ridge
    labels: tuple[str, ...]
    target_space: TargetSpace

    @classmethod
    def fit(
        cls,
        texts: Sequence[str],
        targets: FloatArray,
        labels: tuple[str, ...],
        target_space: TargetSpace,
        alpha: float,
        weights: NDArray[np.float64],
        vectorizer: FeatureUnion | None = None,
        matrix: csr_matrix | None = None,
    ) -> FrenchEmotionEncoder:
        """Learn a linear French-to-emotion map using only aligned fitting rows.

        Args:
            texts: Fitting-only French translations.
            targets: Frozen teacher probabilities or decision margins.
            labels: Official teacher category order.
            target_space: Probabilities or logits supplied as regression targets.
            alpha: Positive ridge regularization strength.
            weights: Positive source-balancing weights fitted on the train split.
            vectorizer: Optional already fitted train-only sparse vocabulary.
            matrix: Matching train-only features for efficient parameter comparisons.

        Returns:
            Fitted, bounded-output French encoder without pretrained assets.

        Raises:
            ValueError: If shapes, target space or fitting values are invalid.
        """
        if (
            targets.shape != (len(texts), len(labels))
            or weights.shape != (len(texts),)
            or not np.isfinite(targets).all()
            or not np.isfinite(weights).all()
            or np.any(weights <= 0)
            or alpha <= 0
            or target_space not in ("scores", "logits")
            or (vectorizer is None) != (matrix is None)
        ):
            raise ValueError(
                "Aligned finite fitting data and positive settings required."
            )
        if vectorizer is None:
            vectorizer = make_vectorizer(40000, 20000)
            matrix = csr_matrix(vectorizer.fit_transform(texts))
        assert matrix is not None
        if matrix.shape[0] != len(texts):
            raise ValueError("Sparse fitting rows differ from the aligned targets.")
        regressor: Ridge = Ridge(alpha=alpha, solver="lsqr", tol=1e-4, max_iter=150)
        regressor.fit(matrix, targets, sample_weight=weights)
        return cls(vectorizer, regressor, labels, target_space)

    def transform_matrix(self, matrix: csr_matrix) -> FloatArray:
        """Score frozen sparse rows and return bounded teacher-compatible axes.

        Args:
            matrix: French TF-IDF features in the fitted vocabulary order.

        Returns:
            Independent float32 emotion scores between zero and one.

        Raises:
            ValueError: If model outputs are nonfinite.
        """
        raw: FloatArray = np.asarray(self.regressor.predict(matrix), dtype=np.float32)
        result: FloatArray = (
            np.asarray(expit(raw), dtype=np.float32)
            if self.target_space == "logits"
            else np.clip(raw, 0, 1)
        )
        if not np.isfinite(result).all():
            raise ValueError("Nonfinite distilled emotion scores.")
        return result

    def transform(
        self, texts: Sequence[str], *, language: str, batch_size: int = 256
    ) -> FloatArray:
        """Encode original French text without translation or vocabulary refitting.

        Args:
            texts: French source texts in their original row order.
            language: Explicit French provenance; must be ``fr``.
            batch_size: Positive maximum rows prepared together.

        Returns:
            Aligned matrix with the same 28 named axes as the English teacher.

        Raises:
            ValueError: If language or batch size is invalid.
        """
        if language != "fr" or batch_size < 1:
            raise ValueError("French provenance and positive batch size required.")
        result: FloatArray = np.empty((len(texts), len(self.labels)), dtype=np.float32)
        for start in range(0, len(texts), batch_size):
            stop: int = min(start + batch_size, len(texts))
            matrix: csr_matrix = csr_matrix(
                self.vectorizer.transform(texts[start:stop])
            )
            result[start:stop] = self.transform_matrix(matrix)
        return result
