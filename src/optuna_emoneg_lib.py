"""optuna_emoneg : données + protocole TabM (copie de outputs/annot_v2/combos/combo_cv.py), sur GPU.

Variables : 214 (features_minimal/feature_names.json) + EMO (kept_vars.json["kept"]["emo"]) + neg2_delta (9).
Protocole d'un essai : 5 plis GroupKFold(leakage_group) ; dans chaque pli, arrêt anticipé sur un
GroupShuffleSplit 20 % (random_state 20261128 + k), puis réentraînement sur tout le pli avec ce nombre
d'époques ; prédiction OOF du pli. Protocole complet = graines 42 / 17 / 73 (moyenne), puis réentraînement
sur les 8 062 phrases (époques = médiane des époques CV) et prédiction des 1 251 discours HanDeSeT.
Le `fit` est celui de teammate_tabm/tabm_minimal/tabm_model.py, à l'identique, mais sur le GPU.
"""
from __future__ import annotations

import copy
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.model_selection import GroupKFold, GroupShuffleSplit
from sklearn.preprocessing import StandardScaler
from torch import nn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "optuna_emoneg"
A2 = ROOT / "outputs" / "annot_v2"
CB = A2 / "combos"
sys.path.insert(0, str(ROOT / "teammate_tabm" / "tabm_minimal"))
from tabm_model import Configuration, create_model, objective, ccc_loss  # noqa: E402

torch.set_num_threads(4)
DEV = torch.device("cuda" if torch.cuda.is_available() else "cpu")
SEEDS = (42, 17, 73)
BASE_CFG = json.load(open(ROOT / "tabm_optuna_all214/best_parameters.json"))["valence"]["configuration"]


def load():
    feats = json.load(open(ROOT / "features_minimal/feature_names.json"))
    feats = list(feats.get("features", feats)) if isinstance(feats, dict) else feats
    kv = json.load(open(A2 / "kept_vars.json", encoding="utf-8"))["kept"]
    negc = [c for c in pd.read_parquet(CB / "eb_neg2_delta.parquet").columns if c != "id"]
    assert len(kv["emo"]) == 44 and len(negc) == 9
    cols = feats + kv["emo"] + negc
    fr = pd.read_parquet(ROOT / "teammate_tabm/tabm_minimal/emobank_train.parquet")[["id", "leakage_group", "valence"]]
    e = pd.read_parquet(ROOT / "data/emobank_214.parquet")
    ef = pd.read_parquet(A2 / "eb_feats.parquet")
    en = pd.read_parquet(CB / "eb_neg2_delta.parquet")
    fr = fr.merge(e[["id"] + feats], on="id").merge(ef, on="id").merge(en, on="id")
    assert len(fr) == 8062 and fr[cols].notna().all().all() and len(cols) == 267
    h214 = pd.read_parquet(ROOT / "outputs/annot_v1/handeset_214.parquet")
    hf = pd.read_parquet(A2 / "handeset_feats.parquet")
    hn = pd.read_parquet(CB / "handeset_neg2_delta.parquet").drop(columns="id", errors="ignore")
    assert len(h214) == len(hf) == len(hn) == 1251 and (h214.id.to_numpy() == hf.id.to_numpy()).all()
    hd = pd.concat([h214, hf.drop(columns="id"), hn], axis=1)
    assert hd[cols].notna().all().all()
    parts = []
    for k, (tr, va) in enumerate(GroupKFold(5).split(fr, groups=fr.leakage_group)):
        fi, st = next(GroupShuffleSplit(1, test_size=0.2, random_state=20261128 + k)
                      .split(tr, groups=fr.iloc[tr].leakage_group))
        parts.append((tr, tr[fi], tr[st], va))
    return dict(fr=fr, hd=hd, cols=cols, x=fr[cols].to_numpy(np.float64), y=fr.valence.to_numpy(np.float64),
                xh=hd[cols].to_numpy(np.float64), parts=parts)


def predict(model, X, bs=8192):
    model.eval()
    with torch.no_grad():
        return torch.cat([model(b).squeeze(-1).mean(dim=1) for b in X.split(bs)])


def fit(features, actual, config: Configuration, seed: int, stopping=None, epochs=None):
    """Identique à tabm_model.fit (même graine, même permutation CPU), calcul sur DEV."""
    model = create_model(features.shape[1], config, seed).to(DEV)
    opt = torch.optim.AdamW(model.parameters(), lr=config.learning_rate, weight_decay=config.weight_decay)
    best_loss, best_epoch, best_state = float("inf"), 0, None
    for epoch in range(1, (epochs or config.epochs) + 1):
        model.train()
        perm = torch.randperm(len(features))
        for idx in perm.tensor_split(max(1, len(features) // config.batch_size)):
            idx = idx.to(DEV)
            opt.zero_grad(set_to_none=True)
            loss = objective(model(features[idx]).squeeze(-1), actual[idx], config.mse_weight)
            if not torch.isfinite(loss):
                raise FloatingPointError("Nonfinite TabM loss.")
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            opt.step()
        if stopping is not None:
            score = float(ccc_loss(predict(model, stopping[0])[:, None], stopping[1]))
            if score < best_loss - 1e-06:
                best_loss, best_epoch, best_state = score, epoch, copy.deepcopy(model.state_dict())
            if epoch - best_epoch >= config.patience:
                break
        else:
            best_epoch = epoch
    if best_state is not None:
        model.load_state_dict(best_state)
    return model, best_epoch


def _t(a):
    return torch.tensor(a, dtype=torch.float32, device=DEV)


def ccc(a, b):
    ma, mb = a.mean(), b.mean()
    return 2 * ((a - ma) * (b - mb)).mean() / (a.var() + b.var() + (ma - mb) ** 2)


def run_fold(D, k, config, seed):
    x, y = D["x"], D["y"]
    tr, fi, st, va = D["parts"][k]
    sc = StandardScaler().fit(x[fi]); m, s = y[fi].mean(), y[fi].std()
    X, Y = _t(sc.transform(x)), _t((y - m) / s)
    _, ep = fit(X[fi], Y[fi], config, seed, (X[st], Y[st]))
    sc = StandardScaler().fit(x[tr]); m, s = y[tr].mean(), y[tr].std()
    X, Y = _t(sc.transform(x)), _t((y - m) / s)
    model, _ = fit(X[tr], Y[tr], config, seed, epochs=ep)
    return va, predict(model, X[va]).cpu().numpy() * s + m, ep


def full_protocol(D, cfg: dict, name: str, log=print):
    """3 graines x 5 plis + réentraînement complet + HanDeSeT. Écrit oof_<name>.parquet et handeset_<name>.parquet."""
    config = Configuration(**cfg)
    x, y, fr, hd = D["x"], D["y"], D["fr"], D["hd"]
    oof, epochs, t0 = np.zeros((3, len(y))), [], time.time()
    for si, seed in enumerate(SEEDS):
        for k in range(5):
            va, p, ep = run_fold(D, k, config, seed)
            oof[si, va] = p
            epochs.append(ep)
            log(f"{name} seed {seed} fold {k} epochs {ep} ({time.time() - t0:.0f} s)")
    pd.DataFrame({"id": fr.id, "actual": y, "pred": oof.mean(0), "p42": oof[0], "p17": oof[1], "p73": oof[2]}) \
        .to_parquet(OUT / f"oof_{name}.parquet", index=False)
    E = int(np.median(epochs))
    sc = StandardScaler().fit(x); m, s = y.mean(), y.std()
    X, Y, XH = _t(sc.transform(x)), _t((y - m) / s), _t(sc.transform(D["xh"]))
    ph = [predict(fit(X, Y, config, seed, epochs=E)[0], XH).cpu().numpy() * s + m for seed in SEEDS]
    pd.DataFrame({"id": hd.id, "tone": hd.tone, "pred": np.mean(ph, 0)}).to_parquet(OUT / f"handeset_{name}.parquet", index=False)
    res = {"name": name, "configuration": cfg, "epochs_cv": epochs, "refit_epochs": E,
           "OOF_CCC_ensemble": float(ccc(y, oof.mean(0))), "OOF_CCC_seed42": float(ccc(y, oof[0])),
           "seconds": time.time() - t0}
    json.dump(res, open(OUT / f"run_{name}.json", "w"), indent=1)
    log(f"terminé {name} CCC OOF {res['OOF_CCC_ensemble']:.4f} (graine 42 : {res['OOF_CCC_seed42']:.4f}) {res['seconds']:.0f} s")
    return res
