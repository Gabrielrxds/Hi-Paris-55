"""TabM with a shared auxiliary ranking classifier (ARC) and FixMatch loss."""
from __future__ import annotations

import copy
import random

import numpy as np
import torch
import torch.nn.functional as F
from tabm import TabM
from torch import Tensor, nn

from tabm_model import Configuration, ccc_loss, objective


class TabMARC(nn.Module):
    """TabM backbone with member regression outputs and a shared ARC head."""
    def __init__(self, n_features: int, config: Configuration, seed: int):
        super().__init__()
        random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
        self.k = config.members
        self.backbone = TabM.make(
            n_num_features=n_features, d_out=None,
            n_blocks=config.blocks, d_block=config.width,
            k=config.members, dropout=config.dropout,
        )
        self.regression_weight = nn.Parameter(torch.empty(config.members, config.width))
        self.regression_bias = nn.Parameter(torch.zeros(config.members))
        nn.init.xavier_uniform_(self.regression_weight)
        self.arc = nn.Linear(config.width, 2)

    def forward(self, x: Tensor) -> tuple[Tensor, Tensor]:
        hidden = self.backbone(x)  # (rows, members, width)
        regression = torch.einsum("bkd,kd->bk", hidden, self.regression_weight)
        regression = regression + self.regression_bias
        return regression, self.arc(hidden)


def predict(model: nn.Module, x: Tensor, batch_size: int = 4096) -> Tensor:
    model.eval()
    with torch.no_grad():
        return torch.cat([model(b)[0].mean(dim=1) for b in x.split(batch_size)])


def _pair_indices(n: int, count: int, device: torch.device) -> tuple[Tensor, Tensor]:
    i = torch.randint(n, (count,), device=device)
    j = torch.randint(n, (count,), device=device)
    keep = i != j
    return i[keep], j[keep]


def arc_supervised_loss(arc: Tensor, y: Tensor, pairs: int = 4096) -> Tensor:
    """Pairwise ARC cross-entropy, with bounded random pair sampling."""
    i, j = _pair_indices(len(y), min(pairs, max(1, len(y) * 4)), y.device)
    different = (y[i] - y[j]).abs() > 1e-6
    i, j = i[different], j[different]
    if not len(i):
        return arc.sum() * 0
    logits = arc[i] - arc[j]  # (pairs, members, two classes)
    labels = (y[i] > y[j]).long()[:, None].expand(-1, arc.shape[1])
    return F.cross_entropy(logits.reshape(-1, 2), labels.reshape(-1))


def arc_fixmatch_loss(model: nn.Module, x: Tensor, threshold: float,
                      weak_noise: float, strong_noise: float, pairs: int = 4096) -> Tensor:
    """FixMatch consistency for ARC pair decisions on unlabeled feature rows."""
    if len(x) < 2:
        return x.sum() * 0
    weak = x + torch.randn_like(x) * weak_noise
    strong = x + torch.randn_like(x) * strong_noise
    _, weak_arc = model(weak)
    _, strong_arc = model(strong)
    i, j = _pair_indices(len(x), min(pairs, len(x) * (len(x)-1)), x.device)
    weak_logits = weak_arc[i] - weak_arc[j]
    strong_logits = strong_arc[i] - strong_arc[j]
    prob = weak_logits.softmax(dim=-1)
    confidence, pseudo = prob.max(dim=-1)
    mask = confidence > threshold
    if not mask.any():
        return strong_logits.sum() * 0
    return F.cross_entropy(strong_logits[mask].reshape(-1, 2), pseudo[mask].reshape(-1))


def fit_arc(features: Tensor, actual: Tensor, config: Configuration, seed: int,
            stopping: tuple[Tensor, Tensor] | None = None, epochs: int | None = None,
            unlabeled: Tensor | None = None, rank_weight: float = .5,
            unlabeled_weight: float = 1., threshold: float = .8,
            weak_noise: float = .01, strong_noise: float = .1,
            unlabeled_batch_size: int = 128) -> tuple[TabMARC, int, list[dict[str, float | int]]]:
    model = TabMARC(features.shape[1], config, seed)
    optimizer = torch.optim.AdamW(model.parameters(), lr=config.learning_rate,
                                  weight_decay=config.weight_decay)
    best_loss, best_epoch, best_state = float("inf"), 0, None
    history = []
    for epoch in range(1, (epochs or config.epochs) + 1):
        model.train()
        permutation = torch.randperm(len(features))
        batches = permutation.tensor_split(max(1, len(features) // config.batch_size))
        for indices in batches:
            bx, by = features[indices], actual[indices]
            regression, arc = model(bx)
            loss = objective(regression, by, config.mse_weight)
            loss = loss + rank_weight * arc_supervised_loss(arc, by)
            if unlabeled is not None and len(unlabeled) > 1 and unlabeled_weight:
                size = min(unlabeled_batch_size, len(unlabeled))
                uids = torch.randint(len(unlabeled), (size,))
                loss = loss + unlabeled_weight * arc_fixmatch_loss(
                    model, unlabeled[uids], threshold, weak_noise, strong_noise
                )
            if not torch.isfinite(loss):
                raise FloatingPointError("Nonfinite TabM+ARC loss.")
            optimizer.zero_grad(set_to_none=True); loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 5.0); optimizer.step()
        record: dict[str, float | int] = {"epoch": epoch, "training_loss": float(loss.detach())}
        if stopping is not None:
            sx, sy = stopping
            model.eval()
            with torch.no_grad():
                validation_prediction = predict(model, sx)[:, None]
                stop_loss = float(ccc_loss(validation_prediction, sy))
            record["stopping_CCC"] = 1 - stop_loss
            if stop_loss < best_loss - 1e-6:
                best_loss, best_epoch = stop_loss, epoch
                best_state = copy.deepcopy(model.state_dict())
            if epoch - best_epoch >= config.patience:
                history.append(record); break
        history.append(record)
    if best_state is not None:
        model.load_state_dict(best_state)
    return model, best_epoch or (epochs or config.epochs), history
