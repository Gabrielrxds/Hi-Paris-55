"""Standalone official TabM training primitives with MSE + CCC loss."""

from __future__ import annotations

import copy
import random
from dataclasses import dataclass

import numpy as np
import torch
from tabm import TabM
from torch import Tensor, nn


@dataclass(frozen=True)
class Configuration:
    """Store fixed architecture, optimization and early stopping settings."""

    epochs: int = 100
    patience: int = 15
    batch_size: int = 1024
    learning_rate: float = 0.001
    weight_decay: float = 0.01
    mse_weight: float = 0.5
    width: int = 64
    blocks: int = 2
    members: int = 8
    dropout: float = 0.3


def ccc_loss(prediction: Tensor, actual: Tensor) -> Tensor:
    """Return mean CCC loss across independently trained ensemble members.

    Args:
        prediction: Matrix shaped (observations, members).
        actual: Vector shaped (observations,).

    Returns:
        Differentiable scalar using population moments.

    Raises:
        ValueError: If shapes mismatch or fewer than two observations exist.
    """
    if prediction.ndim != 2 or actual.shape != (len(prediction),) or len(actual) < 2:
        raise ValueError("CCC requires a prediction matrix and aligned target vector.")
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
    return (1 - concordance).mean()


def objective(prediction: Tensor, actual: Tensor, weight: float) -> Tensor:
    """Combine standardized MSE and independent-member CCC losses.

    Args:
        prediction: Standardized member predictions, shaped (rows, members).
        actual: Standardized annotations, shaped (rows,).
        weight: Relative MSE weight in [0, 1].

    Returns:
        Combined scalar training loss.
    """
    return weight * (prediction - actual[:, None]).square().mean() + (
        1 - weight
    ) * ccc_loss(prediction, actual)


def create_model(features: int, config: Configuration, seed: int) -> TabM:
    """Initialize the official architecture from scratch reproducibly.

    Args:
        features: Number of numeric model inputs.
        config: Fixed architecture and optimizer settings.
        seed: Initialization seed.

    Returns:
        Untrained CPU TabM, without external pretrained weights.
    """
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    return TabM.make(
        n_num_features=features,
        d_out=1,
        n_blocks=config.blocks,
        d_block=config.width,
        k=config.members,
        dropout=config.dropout,
    )


def predict(model: nn.Module, features: Tensor, batch_size: int = 4096) -> Tensor:
    """Predict ensemble means in bounded memory.

    Args:
        model: Fitted TabM.
        features: Standardized input matrix.
        batch_size: Maximum observations per prediction batch.

    Returns:
        Vector of ensemble means in the model's standardized target scale.
    """
    model.eval()
    with torch.no_grad():
        return torch.cat(
            [
                model(batch).squeeze(-1).mean(dim=1)
                for batch in features.split(batch_size)
            ]
        )


def fit(
    features: Tensor,
    actual: Tensor,
    config: Configuration,
    seed: int,
    stopping: tuple[Tensor, Tensor] | None = None,
    epochs: int | None = None,
) -> tuple[TabM, int, list[dict[str, float | int]]]:
    """Fit using inner stopping data or a fixed refit duration.

    Args:
        features: Fitting-only standardized inputs.
        actual: Fitting-only standardized annotations.
        config: Fixed training settings.
        seed: Initialization and batch permutation seed.
        stopping: Optional held-out inner inputs and annotations.
        epochs: Fixed duration when refitting all outer training documents.

    Returns:
        Model, selected epoch and per-epoch diagnostics.

    Raises:
        FloatingPointError: If a nonfinite training loss occurs.
    """
    model: TabM = create_model(features.shape[1], config, seed)
    optimizer: torch.optim.AdamW = torch.optim.AdamW(
        model.parameters(), lr=config.learning_rate, weight_decay=config.weight_decay
    )
    best_loss: float = float("inf")
    best_epoch: int = 0
    best_state: dict[str, Tensor] | None = None
    history: list[dict[str, float | int]] = []
    epoch: int
    for epoch in range(1, (epochs or config.epochs) + 1):
        model.train()
        permutation: Tensor = torch.randperm(len(features))
        batches: tuple[Tensor, ...] = permutation.tensor_split(
            max(1, len(features) // config.batch_size)
        )
        accumulated: float = 0.0
        indices: Tensor
        for indices in batches:
            optimizer.zero_grad(set_to_none=True)
            prediction: Tensor = model(features[indices]).squeeze(-1)
            loss: Tensor = objective(prediction, actual[indices], config.mse_weight)
            if not torch.isfinite(loss):
                raise FloatingPointError("Nonfinite TabM loss.")
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            optimizer.step()
            accumulated += float(loss.detach()) * len(indices)
        record: dict[str, float | int] = {
            "epoch": epoch,
            "training_loss": accumulated / len(features),
        }
        if stopping is not None:
            stop_x: Tensor
            stop_y: Tensor
            stop_x, stop_y = stopping
            score: float = float(ccc_loss(predict(model, stop_x)[:, None], stop_y))
            record["stopping_CCC"] = 1 - score
            if score < best_loss - 1e-06:
                best_loss, best_epoch = (score, epoch)
                best_state = copy.deepcopy(model.state_dict())
            history.append(record)
            if epoch - best_epoch >= config.patience:
                break
        else:
            best_epoch = epoch
            history.append(record)
    if best_state is not None:
        model.load_state_dict(best_state)
    return (model, best_epoch, history)
