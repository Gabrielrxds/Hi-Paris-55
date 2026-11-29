"""arousal_v2 : protocole TabM pour l'AROUSAL (phases 1 à 3).

    teammate_tabm/.venv/Scripts/python src/arousal2_cv.py <variante> [<variante> ...] [--save-models] [--cfg <fichier.json>]

Protocole (identique à optuna_emoneg_lib, cible arousal, configuration tabm_optuna_all214 « arousal ») :
- 5 plis GroupKFold(leakage_group) sur les 8 062 phrases d'EmoBank train ; dans chaque pli, arrêt anticipé sur un
  GroupShuffleSplit 20 % (random_state 20261128 + k), puis réentraînement sur tout le pli avec ce nombre d'époques ;
  graines 42 / 17 / 73 (moyenne) → OOF ;
- réentraînement sur les 8 062 phrases (époques = médiane des 15 époques CV), 3 graines → prédiction Facebook (2 894)
  et sample_x_test (10 000 ; FR et EN, ou EN seulement pour les blocs anglais) ;
- --save-models : garde les 15 modèles de plis (soumission).
Sorties : outputs/arousal_v2/runs/{oof,fb,sample,run}_<variante>.*
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import torch  # noqa: E402
from sklearn.model_selection import GroupKFold, GroupShuffleSplit  # noqa: E402
from sklearn.preprocessing import StandardScaler  # noqa: E402

import arousal2_common as C  # noqa: E402
import optuna_emoneg_lib as L  # noqa: E402

RUNS = C.OUT / "runs"
RUNS.mkdir(exist_ok=True)
SEEDS = (42, 17, 73)
ARO_CFG = json.load(open(C.ROOT / "tabm_optuna_all214/best_parameters.json"))["arousal"]["configuration"]


def kept2():
    p = C.OUT / "kept_vars_v2.json"
    return json.load(open(p))["kept"] if p.exists() else {}


def block_cols(blk):
    k2 = kept2()
    if blk in ("int", "emoa", "war"):
        assert blk in k2, "lancer d'abord arousal2_features.py transfer"
        return k2[blk]
    return C.BLOCKS[blk]


VARIANTS = {"base": [], "emo": ["emo"], "neg": ["neg"], "emoneg": ["emo", "neg"], "yelp": ["yelp"], "sarc": ["sarc"],
            "conc": ["conc"], "war": ["war"], "emoa": ["emoa"], "int": ["int"], "emoa_int": ["emoa", "int"]}


def variant_blocks(name):
    """« <meilleure>+emoa » etc. : les blocs de base sont lus dans le nom."""
    if name in VARIANTS:
        return VARIANTS[name]
    if name.startswith("opt_"):            # opt_<variante>_<essai> : même variables que <variante>
        return variant_blocks(name.split("_", 1)[1].rsplit("_", 1)[0])
    out = []
    for part in name.split("+"):
        out += VARIANTS[part]
    return list(dict.fromkeys(out))


def cols_of(name):
    cols = list(C.FEATURES)
    for b in variant_blocks(name):
        cols += block_cols(b)
    return cols


def en_only(name):
    return any(b in C.EN_ONLY for b in variant_blocks(name))


_CACHE = {}


def frames():
    if not _CACHE:
        fr = pd.read_parquet(C.ROOT / "teammate_tabm/tabm_minimal/emobank_train.parquet")[["id", "leakage_group", "arousal"]]
        e = pd.read_parquet(C.ROOT / "data/emobank_214.parquet")[["id"] + C.FEATURES]
        eb = pd.read_parquet(C.DATA / "eb_blocks.parquet")
        fr = fr.merge(e, on="id").merge(eb, on="id")
        assert len(fr) == 8062
        fb = pd.read_parquet(C.ROOT / "data/facebook_214_clean.parquet")[["id"] + C.FEATURES] \
            .merge(pd.read_parquet(C.DATA / "fb_blocks.parquet"), on="id")
        assert len(fb) == 2894
        # 58 posts Facebook sans mot couvert par le lexique de concrétude → NaN : remplacés par la moyenne EmoBank train
        for c in C.KV["conc"]:
            fb[c] = fb[c].fillna(fr[c].mean())
        sx = pd.read_csv(C.SAMPLE, usecols=["id", "clean_text"] + C.FEATURES, dtype={c: np.float64 for c in C.FEATURES})
        sb = pd.read_parquet(C.DATA / "sample_blocks.parquet")
        assert (sx.id.to_numpy() == sb.id.to_numpy()).all()
        sx = pd.concat([sx, sb.drop(columns="id")], axis=1)
        parts = []
        for k, (tr, va) in enumerate(GroupKFold(5).split(fr, groups=fr.leakage_group)):
            fi, st = next(GroupShuffleSplit(1, test_size=0.2, random_state=20261128 + k)
                          .split(tr, groups=fr.iloc[tr].leakage_group))
            parts.append((tr, tr[fi], tr[st], va))
        _CACHE.update(fr=fr, fb=fb, sx=sx, parts=parts)
    return _CACHE


def data(name):
    F = frames()
    cols = cols_of(name)
    assert F["fr"][cols].notna().all().all() and F["fb"][cols].notna().all().all()
    return dict(fr=F["fr"], cols=cols, x=F["fr"][cols].to_numpy(np.float64), y=F["fr"].arousal.to_numpy(np.float64),
                parts=F["parts"], fb=F["fb"], sx=F["sx"])


def run(name, cfg=None, save_models=False, log=print, tag=None):
    tag = tag or name
    cfg = dict(cfg or ARO_CFG)
    config = L.Configuration(**cfg)
    D = data(name)
    x, y, fr, cols = D["x"], D["y"], D["fr"], D["cols"]
    oof, epochs, t0 = np.zeros((3, len(y))), [], time.time()
    mdir = C.OUT / f"models_{tag}"
    if save_models:
        mdir.mkdir(exist_ok=True)
    for si, seed in enumerate(SEEDS):
        for k, (tr, fi, st, va) in enumerate(D["parts"]):
            sc = StandardScaler().fit(x[fi]); m, s = y[fi].mean(), y[fi].std()
            X, Y = L._t(sc.transform(x)), L._t((y - m) / s)
            _, ep = L.fit(X[fi], Y[fi], config, seed, (X[st], Y[st]))
            sc = StandardScaler().fit(x[tr]); m, s = y[tr].mean(), y[tr].std()
            X, Y = L._t(sc.transform(x)), L._t((y - m) / s)
            model, _ = L.fit(X[tr], Y[tr], config, seed, epochs=ep)
            oof[si, va] = L.predict(model, X[va]).cpu().numpy() * s + m
            epochs.append(ep)
            if save_models:
                torch.save({"state_dict": {kk: v.detach().cpu() for kk, v in model.state_dict().items()}, "features": cols,
                            "input_mean": sc.mean_.tolist(), "input_scale": sc.scale_.tolist(), "target_mean": float(m),
                            "target_scale": float(s), "configuration": cfg, "seed": seed, "epochs": ep, "target": "arousal",
                            "fold": k, "variant": name}, mdir / f"fold_{k}_seed_{seed}.pt")
        log(f"{tag} graine {seed} : époques {epochs[-5:]} ({time.time() - t0:.0f} s)")
    p = oof.mean(0)
    pd.DataFrame({"id": fr.id, "actual": y, "pred": p, "p42": oof[0], "p17": oof[1], "p73": oof[2]}) \
        .to_parquet(RUNS / f"oof_{tag}.parquet", index=False)
    # réentraînement complet → Facebook et sample_x_test
    E = int(np.median(epochs))
    sc = StandardScaler().fit(x); m, s = y.mean(), y.std()
    X, Y = L._t(sc.transform(x)), L._t((y - m) / s)
    fb, sx = D["fb"], D["sx"]
    XF = L._t(sc.transform(fb[cols].to_numpy(np.float64)))
    smask = sx.source.isin(C.EN_SOURCES).to_numpy() if en_only(name) else np.ones(len(sx), bool)
    XS = L._t(sc.transform(sx.loc[smask, cols].to_numpy(np.float64)))
    pf, ps = [], []
    for seed in SEEDS:
        mdl = L.fit(X, Y, config, seed, epochs=E)[0]
        pf.append(L.predict(mdl, XF).cpu().numpy() * s + m)
        ps.append(L.predict(mdl, XS).cpu().numpy() * s + m)
    pd.DataFrame({"id": fb.id, "split": fb.split, "A": fb.A, "V": fb.V, "pred": np.mean(pf, 0)}) \
        .to_parquet(RUNS / f"fb_{tag}.parquet", index=False)
    spred = np.full(len(sx), np.nan)
    spred[smask] = np.mean(ps, 0)
    pd.DataFrame({"id": sx.id, "source": sx.source, "excl": sx.clean_text.fillna("").str.contains("!", regex=False),
                  "pred": spred}).to_parquet(RUNS / f"sample_{tag}.parquet", index=False)
    res = {"name": tag, "variant": name, "n_features": len(cols), "configuration": cfg, "epochs_cv": epochs,
           "n_epochs_at_limit": int(sum(e >= cfg["epochs"] for e in epochs)), "refit_epochs": E,
           "OOF_CCC": float(C.ccc(y, p)), "OOF_CCC_seed42": float(C.ccc(y, oof[0])), "seconds": time.time() - t0}
    json.dump(res, open(RUNS / f"run_{tag}.json", "w"), indent=1)
    log(f"terminé {tag} ({len(cols)} variables) : CCC OOF arousal {res['OOF_CCC']:.4f} (graine 42 {res['OOF_CCC_seed42']:.4f}), "
        f"{res['seconds']:.0f} s")
    return res


if __name__ == "__main__":
    args = sys.argv[1:]
    save = "--save-models" in args
    cfg, tag = None, None
    if "--cfg" in args:
        i = args.index("--cfg")
        cfg = json.load(open(args[i + 1]))
        args = args[:i] + args[i + 2:]
    if "--tag" in args:
        i = args.index("--tag")
        tag = args[i + 1]
        args = args[:i] + args[i + 2:]
    for n in [a for a in args if not a.startswith("--")]:
        r = run(n, cfg, save, tag=tag)
        C.progress(f"variante {r['name']} : CCC OOF arousal {r['OOF_CCC']:.4f}, {r['n_features']} variables, "
                   f"{r['n_epochs_at_limit']} plis à la limite d'époques, {r['seconds']:.0f} s")
