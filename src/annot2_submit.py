"""Soumission +EMO (hors protocole annot_v2, à la demande de l'équipe) : un seul changement contre la 0,56.

Seul changement : la valence des discours ANGLAIS (uk_commons, us_congress) vient de TabM config optuna
entraîné sur 214 + 44 variables emo_* (annotateur GoEmotions), même protocole que la 0,56 (15 modèles de plis =
5 plis GroupKFold(leakage_group) × graines 42 / 17 / 73, prédiction = moyenne des 15 × 8 têtes).
Recopiés tels quels de la 0,56 (`outputs/teacher_optuna_test.parquet`) : la valence des discours FRANÇAIS
(l'annotateur EMO est anglais) et toute l'arousal.

    python src/annot2_submit.py train <base|emo>     # 15 modèles de plis, format de checkpoint de tabm_optuna_all214
    python src/annot2_submit.py feats <x.csv> <sortie.parquet>   # variables emo_* des lignes EN (reprise par morceaux)
    python src/annot2_submit.py predict <x.csv> <emo.parquet> <sortie.parquet> [variante]   # valence EN par les 15 modèles
    python src/annot2_submit.py write                 # soumission finale + contrôles

Le témoin `base` réentraîné sert à vérifier que la chaîne reproduit la 0,56 (corrélation sur x_test EN).
"""
from __future__ import annotations

import json
import sys
import time

import numpy as np
import pandas as pd
import torch
from sklearn.model_selection import GroupKFold, GroupShuffleSplit
from sklearn.preprocessing import StandardScaler

from annot2_common import ROOT, OUT, FEATURES, EB_PARQUET, EB_TRAIN_GROUPS, EN_SOURCES, decision, progress
import annot2_features as AF

sys.path.insert(0, str(ROOT / "teammate_tabm" / "tabm_minimal"))
from tabm_model import Configuration, create_model, fit, predict  # noqa: E402

SUB = OUT / "submit"
SUB.mkdir(exist_ok=True)
EMO = json.load(open(OUT / "kept_vars.json", encoding="utf-8"))["kept"]["emo"]
X_TEST = ROOT / "Hi!ckathon-Challenge-20261127T194916Z-1-001" / "Hi!ckathon-Challenge" / "x_test_final.csv"
REF = ROOT / "outputs" / "teacher_optuna_test.parquet"
torch.set_num_threads(4)


def cols_of(v):
    return FEATURES + (EMO if v == "emo" else [])


def train(v):
    cfg = json.load(open(ROOT / "tabm_optuna_all214/best_parameters.json"))["valence"]["configuration"]
    config = Configuration(**cfg)
    cols = cols_of(v)
    fr = pd.read_parquet(EB_TRAIN_GROUPS)[["id", "leakage_group", "valence"]]
    fr = fr.merge(pd.read_parquet(EB_PARQUET)[["id"] + FEATURES], on="id").merge(pd.read_parquet(OUT / "eb_feats.parquet"), on="id")
    assert len(fr) == 8062
    x, y = fr[cols].to_numpy(np.float64), fr["valence"].to_numpy(np.float64)
    d = SUB / v
    d.mkdir(exist_ok=True)
    oof = np.zeros((3, len(fr)))
    t0 = time.time()
    folds = list(GroupKFold(5).split(fr, groups=fr.leakage_group))
    for si, seed in enumerate((42, 17, 73)):
        for k, (tr, va) in enumerate(folds):
            fi, st = next(GroupShuffleSplit(1, test_size=0.2, random_state=20261128 + k).split(tr, groups=fr.iloc[tr].leakage_group))
            fi, st = tr[fi], tr[st]
            sc = StandardScaler().fit(x[fi]); m, s = y[fi].mean(), y[fi].std()
            X = torch.tensor(sc.transform(x), dtype=torch.float32); Y = torch.tensor((y - m) / s, dtype=torch.float32)
            _, ep, _ = fit(X[fi], Y[fi], config, seed, (X[st], Y[st]))
            sc = StandardScaler().fit(x[tr]); m, s = y[tr].mean(), y[tr].std()
            X = torch.tensor(sc.transform(x), dtype=torch.float32); Y = torch.tensor((y - m) / s, dtype=torch.float32)
            model, _, _ = fit(X[tr], Y[tr], config, seed, epochs=ep)
            oof[si, va] = predict(model, X[va]).numpy() * s + m
            torch.save({"state_dict": model.state_dict(), "features": cols, "input_mean": sc.mean_.tolist(),
                        "input_scale": sc.scale_.tolist(), "target_mean": float(m), "target_scale": float(s),
                        "configuration": cfg, "seed": seed, "epochs": ep, "target": "valence", "fold": k},
                       d / f"fold_{k}_seed_{seed}.pt")
            print(f"{v} seed {seed} fold {k} epochs {ep} ({time.time() - t0:.0f} s)", flush=True)
    p = oof.mean(0)
    ref = pd.read_parquet(OUT / f"tabm_oof_{v}.parquet").set_index("id").reindex(fr.id)["pred"].to_numpy()
    from annot2_common import ccc
    print(f"{v} : CCC OOF {ccc(y, p):.4f} ; écart max avec tabm_oof_{v} (phase 3) {np.abs(p - ref).max():.2e}", flush=True)


def load(v):
    ms = []
    for p in sorted((SUB / v).glob("fold_*_seed_*.pt")):
        ck = torch.load(p, weights_only=True, map_location="cpu")
        m = create_model(len(ck["features"]), Configuration(**ck["configuration"]), ck["seed"])
        m.load_state_dict(ck["state_dict"]); m.eval()
        ms.append((m, ck))
    assert len(ms) == 15, len(ms)
    return ms


def ens(ms, x):
    out = []
    for m, ck in ms:
        z = torch.tensor((x - np.asarray(ck["input_mean"])) / np.asarray(ck["input_scale"]), dtype=torch.float32)
        with torch.no_grad():
            h = torch.cat([m(b).squeeze(-1) for b in z.split(8192)]).numpy()
        out.append(h * ck["target_scale"] + ck["target_mean"])
    return np.concatenate(out, axis=1).mean(1)


def feats(src, dst, chunk=20_000):
    """Variables emo_* des lignes EN de src (reprise : un fichier par morceau)."""
    AF.ONLY = {"emo"}
    part_dir = SUB / (dst.stem + "_parts")
    part_dir.mkdir(exist_ok=True)
    t0 = time.time()
    i = 0
    for ch in pd.read_csv(src, usecols=["id", "clean_text", "source"], dtype={"id": np.int64, "clean_text": str, "source": str}, chunksize=chunk):
        ch = ch[ch.source.isin(EN_SOURCES)]
        pp = part_dir / f"{i:03d}.parquet"
        i += 1
        if pp.exists() or ch.empty:
            continue
        f = AF.block_features(ch.clean_text.fillna("").tolist())
        assert list(f.columns) == EMO and f.notna().all().all()
        f.insert(0, "id", ch.id.to_numpy())
        f.to_parquet(pp)
        print(f"  morceau {i} : {len(ch)} lignes EN ({time.time() - t0:.0f} s)", flush=True)
    out = pd.concat([pd.read_parquet(p) for p in sorted(part_dir.glob("*.parquet"))], ignore_index=True)
    out.to_parquet(dst)
    print(f"écrit {dst} : {len(out)} lignes ({time.time() - t0:.0f} s)", flush=True)


def predict_en(src, emo_path, dst, variants=("base", "emo")):
    t0 = time.time()
    em = pd.read_parquet(emo_path).set_index("id")
    models = {v: load(v) for v in variants}
    parts = []
    for ch in pd.read_csv(src, usecols=["id", "source"] + FEATURES, dtype={c: np.float64 for c in FEATURES} | {"id": np.int64, "source": str},
                          chunksize=50_000):
        ch = ch[ch.source.isin(EN_SOURCES)].reset_index(drop=True)
        if ch.empty:
            continue
        e = em.reindex(ch.id)
        assert e.notna().all().all(), "variables emo manquantes"
        full = pd.concat([ch, e.reset_index(drop=True)], axis=1)
        r = ch[["id", "source"]].copy()
        for v, ms in models.items():
            r[f"valence_{v}"] = ens(ms, full[cols_of(v)].to_numpy(np.float64))
        parts.append(r)
        print(f"  {sum(map(len, parts)):,} lignes EN ({time.time() - t0:.0f} s)", flush=True)
    pd.concat(parts, ignore_index=True).to_parquet(dst, index=False)
    print(f"écrit {dst} ({time.time() - t0:.0f} s)", flush=True)


def write():
    ref = pd.read_parquet(REF)
    tmpl = pd.read_csv(ROOT / "Hi!ckathon-Challenge-20261127T194916Z-1-001" / "Hi!ckathon-Challenge" / "y_test_zero.csv")
    en = pd.read_parquet(SUB / "xtest_en_valence.parquet").set_index("id")
    ref["id"] = ref["id"].astype(np.int64)
    assert len(ref) == len(tmpl) == 372_812 and (ref.id.to_numpy() == tmpl.id.to_numpy()).all()
    is_en = ref.source.isin(EN_SOURCES).to_numpy()
    assert set(en.index) == set(ref.id[is_en]) and len(en) == is_en.sum()
    # vérification de la chaîne : le témoin réentraîné ici doit reproduire la 0,56 sur les discours EN
    b = en.reindex(ref.id[is_en])["valence_base"].to_numpy()
    o = ref.valence.to_numpy()[is_en]
    chk = {"corr_base_vs_0.56_EN": float(np.corrcoef(b, o)[0, 1]), "max_abs_diff_base_vs_0.56_EN": float(np.abs(b - o).max())}
    val = ref.valence.to_numpy().copy()
    val[is_en] = en.reindex(ref.id[is_en])["valence_emo"].to_numpy()
    sub = pd.DataFrame({"id": tmpl.id, "valence_chunks_weighted_mean": np.clip(val, 0, 1),
                        "arousal_chunks_weighted_mean": np.clip(ref.arousal.to_numpy(), 0, 1)})
    assert list(sub.columns) == list(tmpl.columns)
    assert (sub.id.to_numpy() == tmpl.id.to_numpy()).all() and sub.notna().all().all()
    assert sub.iloc[:, 1:].ge(0).all().all() and sub.iloc[:, 1:].le(1).all().all()
    assert np.array_equal(sub.arousal_chunks_weighted_mean.to_numpy(), np.clip(ref.arousal.to_numpy(), 0, 1))
    assert np.array_equal(sub.valence_chunks_weighted_mean.to_numpy()[~is_en], np.clip(o_fr := ref.valence.to_numpy()[~is_en], 0, 1))
    dst = ROOT / "outputs" / "submission_annot2_emo.csv"
    assert not dst.exists(), f"{dst} existe déjà : ne pas écraser"
    sub.to_csv(dst, index=False)
    e = val[is_en]
    stats = {**chk, "n_en_changed": int(is_en.sum()), "corr_emo_vs_0.56_EN": float(np.corrcoef(e, o)[0, 1]),
             "EN_mean_0.56": float(o.mean()), "EN_std_0.56": float(o.std()), "EN_mean_emo": float(e.mean()), "EN_std_emo": float(e.std()),
             "all_std_0.56": float(ref.valence.std()), "all_std_emo": float(sub.valence_chunks_weighted_mean.std()),
             "corr_all_vs_0.56": float(np.corrcoef(sub.valence_chunks_weighted_mean, ref.valence)[0, 1]), "file": str(dst.relative_to(ROOT))}
    json.dump(stats, open(SUB / "submission_check.json", "w", encoding="utf-8"), indent=1)
    print(json.dumps(stats, indent=1))
    progress(f"Soumission +EMO écrite (non soumise) : {dst.name} ; contrôles {json.dumps(stats)}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "train":
        train(sys.argv[2])
    elif cmd == "feats":
        from pathlib import Path
        feats(sys.argv[2], Path(sys.argv[3]))
    elif cmd == "predict":
        predict_en(sys.argv[2], sys.argv[3], sys.argv[4], tuple(sys.argv[5:]) or ("base", "emo"))
    elif cmd == "write":
        write()
