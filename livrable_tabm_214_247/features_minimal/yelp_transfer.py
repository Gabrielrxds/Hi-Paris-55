"""Learn five Yelp rating features and their simplex-preserving French transfer."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray
from scipy.sparse import csr_matrix
from scipy.special import softmax
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.pipeline import FeatureUnion

from .emotion_transfer import FloatArray, make_vectorizer

LABELS: tuple[str, ...] = tuple(f"star_{number}" for number in range(1, 6))
FEATURE_NAMES: tuple[str, ...] = tuple(f"yelp_probability_{label}" for label in LABELS)


def normalize_probabilities(values: FloatArray) -> FloatArray:
    """Normalize nonnegative five-head probabilities without silently imputing rows.

    Args:
        values: Finite nonnegative matrix with five columns and positive row sums.

    Returns:
        Float32 rating probabilities summing to one per example.

    Raises:
        ValueError: If dimensions, positivity or finiteness are invalid.
    """
    matrix: FloatArray = np.asarray(values, dtype=np.float32)
    if (
        matrix.ndim != 2
        or matrix.shape[1] != 5
        or not np.isfinite(matrix).all()
        or np.any(matrix < 0)
    ):
        raise ValueError("Expected five finite nonnegative rating heads.")
    totals: FloatArray = matrix.sum(axis=1, keepdims=True)
    if np.any(totals <= 0):
        raise ValueError("Rating probabilities have a zero row sum.")
    return np.asarray(matrix / totals, dtype=np.float32)


def centered_log_probabilities(probabilities: FloatArray) -> FloatArray:
    """Represent a categorical distribution as identifiable softmax logits.

    Args:
        probabilities: Five rating probabilities per English bilingual sentence.

    Returns:
        Stable log probabilities centered to mean zero over the five classes.

    Raises:
        ValueError: If probability dimensions or values are invalid.
    """
    values: FloatArray = normalize_probabilities(probabilities)
    logarithms: FloatArray = np.log(np.maximum(values, np.float32(1e-6)))
    return np.asarray(logarithms - logarithms.mean(axis=1, keepdims=True), np.float32)


@dataclass
class YelpEncoder:
    """Store five from-scratch binary rating classifiers with normalized outputs."""

    vectorizer: FeatureUnion
    classifiers: tuple[LogisticRegression, ...]
    labels: tuple[str, ...] = LABELS

    @classmethod
    def fit(
        cls,
        texts: Sequence[str],
        labels: NDArray[np.int64],
        *,
        word_limit: int = 50000,
        char_limit: int = 30000,
        regularization: float = 4.0,
    ) -> YelpEncoder:
        """Fit bounded TF-IDF vocabulary and five independent logistic classifiers.

        Args:
            texts: External Yelp fitting texts only, in label order.
            labels: Integer rating class indices from zero to four.
            word_limit: Maximum word unigram/bigram vocabulary.
            char_limit: Maximum within-word character 3-5-gram vocabulary.
            regularization: Fixed positive inverse logistic regularization C.

        Returns:
            Frozen English-only classifier without any pretrained parameters.

        Raises:
            ValueError: If labels are invalid or a rating class is absent.
            RuntimeError: If the fixed convergence limit is reached.
        """
        if (
            labels.shape != (len(texts),)
            or set(labels.tolist()) != set(range(5))
            or regularization <= 0
        ):
            raise ValueError("Expected all five rating classes and aligned texts.")
        vectorizer: FeatureUnion = make_vectorizer(word_limit, char_limit)
        matrix: csr_matrix = csr_matrix(vectorizer.fit_transform(texts))
        print(f"Yelp TF-IDF: {matrix.shape}, {matrix.nnz:,} nonzeros", flush=True)
        classifiers: list[LogisticRegression] = []
        for number in range(5):
            classifier: LogisticRegression = LogisticRegression(
                C=regularization, solver="liblinear", max_iter=300, random_state=42
            )
            classifier.fit(matrix, labels == number)
            if int(classifier.n_iter_.max()) >= 300:
                raise RuntimeError(
                    "Yelp classifier reached the fixed convergence limit."
                )
            classifiers.append(classifier)
            print(
                f"Yelp star {number + 1}: converged in {int(classifier.n_iter_.max())} iterations",
                flush=True,
            )
        return cls(vectorizer, tuple(classifiers))

    def transform(
        self, texts: Sequence[str], *, language: str, batch_size: int = 256
    ) -> FloatArray:
        """Score original English texts in bounded sparse batches.

        Args:
            texts: English texts, including empty strings if present.
            language: Required explicit English provenance.
            batch_size: Positive maximum number of texts transformed together.

        Returns:
            Five float32 normalized class probabilities in one-to-five star order.

        Raises:
            ValueError: If language, batch size, axes or classifier scores fail.
        """
        if (
            language != "en"
            or batch_size < 1
            or len(self.classifiers) != 5
            or self.labels != LABELS
        ):
            raise ValueError(
                "Expected English provenance and five ordered classifiers."
            )
        result: FloatArray = np.empty((len(texts), 5), dtype=np.float32)
        for start in range(0, len(texts), batch_size):
            stop: int = min(start + batch_size, len(texts))
            matrix: csr_matrix = csr_matrix(
                self.vectorizer.transform(texts[start:stop])
            )
            raw: FloatArray = np.column_stack(
                [
                    classifier.predict_proba(matrix)[:, 1]
                    for classifier in self.classifiers
                ]
            ).astype(np.float32)
            result[start:stop] = normalize_probabilities(raw)
        return result


@dataclass
class FrenchYelpEncoder:
    """Store a sparse French regression of English rating-distribution logits."""

    vectorizer: FeatureUnion
    regressor: Ridge
    labels: tuple[str, ...] = LABELS

    @classmethod
    def fit(
        cls,
        texts: Sequence[str],
        probabilities: FloatArray,
        weights: NDArray[np.float64],
        alpha: float,
        *,
        vectorizer: FeatureUnion | None = None,
        matrix: csr_matrix | None = None,
    ) -> FrenchYelpEncoder:
        """Distill English distributions using train-only French sparse features.

        Args:
            texts: French translations from fitting-only bilingual groups.
            probabilities: Frozen teacher distributions on corresponding English.
            weights: Positive source-balancing weights with one entry per pair.
            alpha: Positive ridge regularization chosen using bilingual dev only.
            vectorizer: Optional fitting-only vocabulary shared across candidates.
            matrix: Matching fitting-only matrix, supplied with the vectorizer.

        Returns:
            French encoder preserving the five-class probability simplex.

        Raises:
            ValueError: If fitting data, weights, resources or alpha are invalid.
        """
        targets: FloatArray = centered_log_probabilities(probabilities)
        if (
            targets.shape != (len(texts), 5)
            or weights.shape != (len(texts),)
            or not np.isfinite(weights).all()
            or np.any(weights <= 0)
            or alpha <= 0
            or (vectorizer is None) != (matrix is None)
        ):
            raise ValueError("Invalid aligned French distillation inputs.")
        if vectorizer is None:
            vectorizer = make_vectorizer(40000, 20000)
            matrix = csr_matrix(vectorizer.fit_transform(texts))
        assert matrix is not None
        if matrix.shape[0] != len(texts):
            raise ValueError("French sparse row count differs from teacher scores.")
        regressor: Ridge = Ridge(alpha=alpha, solver="lsqr", tol=1e-4, max_iter=150)
        regressor.fit(matrix, targets, sample_weight=weights)
        return cls(vectorizer, regressor)

    def transform_matrix(self, matrix: csr_matrix) -> FloatArray:
        """Predict a finite categorical distribution from frozen sparse rows.

        Args:
            matrix: French TF-IDF features in the fitting vocabulary order.

        Returns:
            Five normalized float32 rating scores in one-to-five star order.

        Raises:
            ValueError: If the predicted logits are nonfinite.
        """
        logits: FloatArray = np.asarray(self.regressor.predict(matrix), np.float32)
        if not np.isfinite(logits).all():
            raise ValueError("Nonfinite French rating logits.")
        return normalize_probabilities(np.asarray(softmax(logits, axis=1), np.float32))

    def transform(
        self, texts: Sequence[str], *, language: str, batch_size: int = 256
    ) -> FloatArray:
        """Infer French rating scores without translation or preprocessing refits.

        Args:
            texts: Ordered original French texts.
            language: Required explicit French provenance.
            batch_size: Positive maximum number of texts prepared together.

        Returns:
            Five normalized rating probabilities with shape (number of texts, 5).

        Raises:
            ValueError: If language, batch size or model outputs are invalid.
        """
        if language != "fr" or batch_size < 1:
            raise ValueError("French provenance and a positive batch size required.")
        result: FloatArray = np.empty((len(texts), 5), dtype=np.float32)
        for start in range(0, len(texts), batch_size):
            stop: int = min(start + batch_size, len(texts))
            result[start:stop] = self.transform_matrix(
                csr_matrix(self.vectorizer.transform(texts[start:stop]))
            )
        return result
