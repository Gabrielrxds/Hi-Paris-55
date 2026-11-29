"""Learn optional English emotion features from human annotations only."""

from __future__ import annotations

import unicodedata
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from typing import Literal

import numpy as np
from numpy.typing import NDArray
from scipy.sparse import csr_matrix
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.pipeline import FeatureUnion

FloatArray = NDArray[np.float32]
Representation = Literal["probabilities", "margins", "semantic"]


def text_key(text: str) -> str:
    """Normalize Unicode, case and whitespace for exact decontamination.

    Args:
        text: Original source text.

    Returns:
        Stable normalized comparison key, without removing punctuation.
    """
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def word_windows(text: str, size: int = 128) -> Iterator[tuple[str, int]]:
    """Partition a speech without dropping its ending or duplicating tokens.

    Args:
        text: English input speech.
        size: Maximum whitespace-delimited words per window.

    Yields:
        Window text and its word count; empty inputs yield one empty window.

    Raises:
        ValueError: If the window size is not positive.
    """
    if size < 1:
        raise ValueError("Window size must be positive.")
    words: list[str] = text.split()
    if not words:
        yield "", 0
    for start in range(0, len(words), size):
        part: list[str] = words[start : start + size]
        yield " ".join(part), len(part)


def make_vectorizer(word_limit: int = 50000, char_limit: int = 30000) -> FeatureUnion:
    """Create bounded sparse word/character features with no downloaded assets.

    Args:
        word_limit: Maximum learned word unigram and bigram vocabulary.
        char_limit: Maximum learned within-word character n-gram vocabulary.

    Returns:
        Unfitted, float32 sparse feature union.

    Raises:
        ValueError: If either vocabulary limit is not positive.
    """
    if min(word_limit, char_limit) < 1:
        raise ValueError("Vocabulary limits must be positive.")
    return FeatureUnion(
        [
            (
                "word",
                TfidfVectorizer(
                    ngram_range=(1, 2),
                    max_features=word_limit,
                    min_df=2,
                    sublinear_tf=True,
                    strip_accents="unicode",
                    dtype=np.float32,
                ),
            ),
            (
                "char",
                TfidfVectorizer(
                    analyzer="char_wb",
                    ngram_range=(3, 5),
                    max_features=char_limit,
                    min_df=3,
                    sublinear_tf=True,
                    strip_accents="unicode",
                    dtype=np.float32,
                ),
            ),
        ],
        n_jobs=1,
    )


@dataclass
class EmotionEncoder:
    """Store an externally supervised bottleneck and an unsupervised control."""

    vectorizer: FeatureUnion
    classifier: OneVsRestClassifier
    projection: TruncatedSVD
    labels: tuple[str, ...]

    @classmethod
    def fit(
        cls,
        texts: Sequence[str],
        labels: NDArray[np.int8],
        names: tuple[str, ...],
        dimensions: int = 32,
        word_limit: int = 50000,
        char_limit: int = 30000,
    ) -> EmotionEncoder:
        """Learn every vocabulary and parameter exclusively on external train.

        Args:
            texts: Deduplicated external fitting texts, excluding target texts.
            labels: Aligned binary multilabel annotations.
            names: Annotation names in their official column order.
            dimensions: Size of the unsupervised semantic comparison features.
            word_limit: Maximum word vocabulary size.
            char_limit: Maximum character vocabulary size.

        Returns:
            Fitted encoder; the classifier scores are not VAD annotations.

        Raises:
            ValueError: If labels are invalid, constant or misaligned.
        """
        if (
            labels.shape != (len(texts), len(names))
            or not names
            or len(set(names)) != len(names)
            or not np.isin(labels, (0, 1)).all()
            or np.any(labels.sum(axis=0) == 0)
            or np.any(labels.sum(axis=0) == len(texts))
            or dimensions < 1
        ):
            raise ValueError("Expected aligned, nonconstant binary emotion labels.")
        vectorizer: FeatureUnion = make_vectorizer(word_limit, char_limit)
        matrix: csr_matrix = csr_matrix(vectorizer.fit_transform(texts))
        if dimensions >= min(matrix.shape):
            raise ValueError("Semantic dimension exceeds the fitting matrix rank.")
        classifier: OneVsRestClassifier = OneVsRestClassifier(
            LogisticRegression(
                C=4.0, solver="liblinear", max_iter=300, random_state=42
            ),
            n_jobs=1,
        )
        classifier.fit(matrix, labels)
        projection: TruncatedSVD = TruncatedSVD(
            n_components=dimensions, n_iter=5, random_state=42
        ).fit(matrix)
        return cls(vectorizer, classifier, projection, names)

    def feature_names(self, representation: Representation) -> tuple[str, ...]:
        """Return stable names for one learned representation.

        Args:
            representation: External probabilities, margins or semantic control.

        Returns:
            Ordered feature column names.

        Raises:
            ValueError: If the representation is unknown.
        """
        if representation == "semantic":
            return tuple(
                f"goemotions_svd_{index:02d}"
                for index in range(self.projection.n_components)
            )
        if representation not in ("probabilities", "margins"):
            raise ValueError("Unknown emotion representation.")
        return tuple(f"goemotions_{representation}_{label}" for label in self.labels)

    def transform(
        self,
        texts: Sequence[str],
        representation: Representation = "probabilities",
        *,
        language: str,
        batch_size: int = 256,
    ) -> FloatArray:
        """Encode English texts in bounded sparse batches, preserving row order.

        Args:
            texts: English texts, including empty strings if present.
            representation: Frozen external representation to return.
            language: Explicit English provenance; only ``en`` is supported.
            batch_size: Maximum rows transformed together.

        Returns:
            Finite float32 matrix, including a correctly shaped empty result.

        Raises:
            ValueError: If language, batch size or feature values are invalid.
        """
        if language != "en" or batch_size < 1:
            raise ValueError(
                "This encoder requires English texts and positive batches."
            )
        columns: int = len(self.feature_names(representation))
        result: FloatArray = np.empty((len(texts), columns), dtype=np.float32)
        for start in range(0, len(texts), batch_size):
            stop: int = min(start + batch_size, len(texts))
            matrix: csr_matrix = csr_matrix(
                self.vectorizer.transform(texts[start:stop])
            )
            if representation == "probabilities":
                values: FloatArray = self.classifier.predict_proba(matrix)
            elif representation == "margins":
                values = self.classifier.decision_function(matrix)
            else:
                values = self.projection.transform(matrix)
            result[start:stop] = values
        if not np.isfinite(result).all():
            raise ValueError("Nonfinite external emotion features.")
        return result

    def window_statistics(
        self,
        texts: Sequence[str],
        *,
        language: str,
        window_words: int = 128,
        batch_size: int = 256,
    ) -> FloatArray:
        """Keep emotional peaks and variation in speeches of arbitrary length.

        Args:
            texts: English speeches in source order.
            language: Explicit English provenance.
            window_words: Maximum nonoverlapping words per segment.
            batch_size: Maximum windows scored in one sparse batch.

        Returns:
            Weighted means, maxima and weighted population standard deviations
            in that order, with three columns per official emotion category.

        Raises:
            ValueError: If language or window/batch sizes are invalid.
        """
        if language != "en" or min(window_words, batch_size) < 1:
            raise ValueError(
                "English provenance and positive window/batch sizes required."
            )
        result: FloatArray = np.zeros((len(texts), 3 * len(self.labels)), np.float32)
        for row, text in enumerate(texts):
            total: int = 0
            mean: NDArray[np.float64] = np.zeros(len(self.labels), dtype=np.float64)
            second: NDArray[np.float64] = np.zeros_like(mean)
            maximum: NDArray[np.float64] = np.zeros_like(mean)
            pending: list[str] = []
            weights: list[int] = []
            for window, count in word_windows(text, window_words):
                pending.append(window)
                weights.append(max(count, 1))
                if len(pending) < batch_size:
                    continue
                values: FloatArray = self.transform(pending, language=language)
                weight: NDArray[np.float64] = np.asarray(weights, dtype=np.float64)
                mean += weight @ values
                second += weight @ np.square(values.astype(np.float64))
                maximum = np.maximum(maximum, values.max(axis=0))
                total += sum(weights)
                pending.clear()
                weights.clear()
            if pending:
                values = self.transform(pending, language=language)
                weight = np.asarray(weights, dtype=np.float64)
                mean += weight @ values
                second += weight @ np.square(values.astype(np.float64))
                maximum = np.maximum(maximum, values.max(axis=0))
                total += sum(weights)
            mean /= total
            deviation: NDArray[np.float64] = np.sqrt(
                np.maximum(second / total - mean**2, 0)
            )
            result[row] = np.concatenate((mean, maximum, deviation))
        return result
