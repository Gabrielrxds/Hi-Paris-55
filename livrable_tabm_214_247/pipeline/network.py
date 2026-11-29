"""The retained official TabM architecture and exact training objectives."""

from __future__ import annotations

import copy
import random
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, cast

import numpy as np
import torch
from tabm import TabM
from torch import Tensor, nn


@dataclass(frozen=True)
class Configuration:
    """Store architecture, AdamW and inner early-stopping parameters."""

    epochs: int = 100
    patience: int = 15
    batch_size: int = 1024
    learning_rate: float = 0.001
    weight_decay: float = 0.001
    mse_weight: float = 0.5
    width: int = 64
    blocks: int = 2
    members: int = 8
    dropout: float = 0.15


def ccc_loss(prediction: Tensor, actual: Tensor) -> Tensor:
    """Compute population-moment CCC loss independently for each member.

    Args:
        prediction: Standardized predictions, shaped rows by members.
        actual: Aligned standardized target vector.

    Returns:
        Mean differentiable member loss.

    Raises:
        ValueError: If shapes mismatch or fewer than two rows are supplied.
    """
    if prediction.ndim != 2 or actual.shape != (len(prediction),) or len(actual) < 2:
        raise ValueError("CCC needs aligned predictions and at least two rows.")
    truth: Tensor = actual[:, None]
    centered_truth: Tensor = truth - truth.mean(dim=0)
    centered_prediction: Tensor = prediction - prediction.mean(dim=0)
    covariance: Tensor = (centered_truth * centered_prediction).mean(dim=0)
    denominator: Tensor = (
        centered_truth.square().mean(dim=0)
        + centered_prediction.square().mean(dim=0)
        + (truth.mean(dim=0) - prediction.mean(dim=0)).square()
    )
    concordance: Tensor = torch.where(
        denominator > 0,
        2 * covariance / denominator.clamp_min(torch.finfo(prediction.dtype).tiny),
        torch.ones_like(denominator),
    )
    return cast(Tensor, (1 - concordance).mean())


def create_model(features: int, config: Configuration, seed: int) -> nn.Module:
    """Initialize the official CPU TabM reproducibly from scratch.

    Args:
        features: Number of numeric input columns.
        config: Architecture settings.
        seed: Initialization and batch-order seed.

    Returns:
        Untrained TabM network.
    """
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    return cast(
        nn.Module,
        TabM.make(
            n_num_features=features,
            d_out=1,
            n_blocks=config.blocks,
            d_block=config.width,
            k=config.members,
            dropout=config.dropout,
        ),
    )


def predict(model: nn.Module, features: Tensor, batch_size: int = 4096) -> Tensor:
    """Average internal member predictions in bounded memory.

    Args:
        model: Fitted CPU network.
        features: Standardized float32 inputs.
        batch_size: Maximum observations per forward pass.

    Returns:
        Standardized target vector.
    """
    model.eval()
    with torch.no_grad():
        return torch.cat(
            [
                model(batch).squeeze(-1).mean(dim=1)
                for batch in cast(Callable[[int], tuple[Tensor, ...]], features.split)(
                    batch_size
                )
            ]
        )


def fit(
    features: Tensor,
    actual: Tensor,
    config: Configuration,
    seed: int,
    mode: str,
    epochs: int | None = None,
    stopping: tuple[Tensor, Tensor] | None = None,
) -> tuple[nn.Module, int]:
    """Fit weighted MSE/CCC or CCC alone using the original batch construction.

    Args:
        features: Fitting-only standardized float32 matrix.
        actual: Fitting-only standardized float32 labels.
        config: Frozen training parameters.
        seed: Initialization and shuffle seed.
        mode: weighted for arousal, ccc_only for valence.
        epochs: Fixed refit duration; otherwise use config.epochs.
        stopping: Optional inner stopping matrix and standardized labels.

    Returns:
        Fitted network and selected duration.

    Raises:
        ValueError: If settings or observations are invalid.
        FloatingPointError: If optimization becomes nonfinite.
    """
    if mode not in ("weighted", "ccc_only") or len(features) < 2:
        raise ValueError("Invalid training mode or fewer than two fitting rows.")
    model: nn.Module = create_model(features.shape[1], config, seed)
    optimizer: torch.optim.AdamW = torch.optim.AdamW(
        model.parameters(), lr=config.learning_rate, weight_decay=config.weight_decay
    )
    best: float = float("inf")
    duration: int = 0
    best_state: dict[str, Any] | None = None
    for epoch in range(1, (epochs or config.epochs) + 1):
        model.train()
        permutation: Tensor = torch.randperm(len(features))
        for indices in permutation.tensor_split(
            max(1, len(features) // config.batch_size)
        ):
            optimizer.zero_grad(set_to_none=True)
            prediction: Tensor = model(features[indices]).squeeze(-1)
            mse: Tensor = (prediction - actual[indices, None]).square().mean()
            cccl: Tensor = ccc_loss(prediction, actual[indices])
            loss: Tensor = (
                cccl
                if mode == "ccc_only"
                else config.mse_weight * mse + (1 - config.mse_weight) * cccl
            )
            if not torch.isfinite(loss):
                raise FloatingPointError("Nonfinite TabM loss.")
            cast(Callable[[], None], loss.backward)()
            nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            optimizer.step()
        if stopping is None:
            duration = epoch
        else:
            stop_x: Tensor
            stop_y: Tensor
            stop_x, stop_y = stopping
            score: float = float(ccc_loss(predict(model, stop_x)[:, None], stop_y))
            if score < best - 1e-6:
                best, duration = score, epoch
                best_state = copy.deepcopy(model.state_dict())
            if epoch - duration >= config.patience:
                break
    if best_state is not None:
        model.load_state_dict(best_state)
    return model, duration
