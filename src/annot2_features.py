"""Phase 2 de annot_v2 : variables de niveau créées par les annotateurs gardés en phase 1, puis filtre KS.

    python src/annot2_features.py

Textes notés : EmoBank (10 062), HanDeSeT (utt1–utt5 concaténés, 1 251), discours EN de sample_x_test.csv.
Pas de variables de structure (nombre de phrases, écart-type) — leçon 1 de la v1.
Filtre de transfert défini à l'avance : KS(EmoBank, discours EN de sample_x_test) > 0,5 → variable exclue.
Sorties : eb_feats.parquet, handeset_feats.parquet, sample_en_feats.parquet, transfer_check.csv, kept_vars.json.
"""
from __future__ import annotations

import json
import re

import joblib
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp

from annot2_common import (OUT, MODELS, EMOTIONS, SENT_GROUPS, EB_PARQUET, SAMPLE_CSV, EN_SOURCES, split_sentences, n_words,
                           decision, progress, load_tone, transform)

KS_MAX = 0.5


ONLY: set | None = None  # restreint les blocs calculés (ex. {"emo"} pour la soumission)


def kept(block):
    if ONLY is not None and block not in ONLY:
        return False
    p = OUT / f"phase1_{block}.json"
    return p.exists() and json.load(open(p, encoding="utf-8"))["keep"]


def sentence_table(texts):
    texts = ["" if not isinstance(t, str) else t for t in texts]
    sents = [split_sentences(t) for t in texts]
    flat = [s for ss in sents for s in ss]
    owner = np.repeat(np.arange(len(texts)), [len(ss) for ss in sents])
    w = np.array([max(n_words(s), 1) for s in flat], float)
    return texts, flat, owner, w


def agg(vals, owner, w, n, how):
    s = pd.DataFrame({"o": owner, "v": vals, "w": w, "vw": vals * w})
    g = s.groupby("o")
    out = {"mean": g.v.mean(), "min": g.v.min(), "max": g.v.max(), "last": g.v.last(), "wmean": g.vw.sum() / g.w.sum()}
    return {k: out[k].reindex(range(n)).to_numpy() for k in how}


def block_features(texts):
    texts, flat, owner, w = sentence_table(texts)
    n = len(texts)
    F = {}
    if kept("emo"):
        A = joblib.load(MODELS / "emo.joblib")
        Xf, Xs = transform(A["vec"], texts), transform(A["vec"], flat)  # une seule vectorisation pour les 28 modèles
        pf = np.column_stack([m.predict_proba(Xf)[:, 1] for m in A["models"]])
        ps = np.column_stack([m.predict_proba(Xs)[:, 1] for m in A["models"]])
        for j, e in enumerate(EMOTIONS):
            F[f"emo_{e}"] = pf[:, j]
        for g, members in SENT_GROUPS.items():
            idx = [EMOTIONS.index(e) for e in members]
            F[f"emo_g{g}_full"] = pf[:, idx].sum(1)
            for k, v in agg(ps[:, idx].sum(1), owner, w, n, ("mean", "min", "max")).items():
                F[f"emo_g{g}_{k}"] = v
    if kept("yelp"):
        A = joblib.load(MODELS / "yelp.joblib")
        sc = lambda t: np.clip(A["model"].predict(transform(A["vec"], t)) / 4.0, 0, 1)
        F["yelp_full"] = sc(texts)
        for k, v in agg(sc(flat), owner, w, n, ("mean", "wmean", "min", "max", "last")).items():
            F[f"yelp_{k}"] = v
    if kept("vote"):
        A = joblib.load(MODELS / "vote.joblib")
        sc = lambda t: A["model"].predict_proba(transform(A["vec"], t))[:, 1]
        F["vote_full"] = sc(texts)
        for k, v in agg(sc(flat), owner, w, n, ("mean", "min", "max", "last")).items():
            F[f"vote_{k}"] = v
    if kept("sarc"):
        A = joblib.load(MODELS / "sarc.joblib")
        sc = lambda t: A["model"].predict_proba(transform(A["vec"], t))[:, 1]
        F["sarc_full"] = sc(texts)
        for k, v in agg(sc(flat), owner, w, n, ("mean", "max")).items():
            F[f"sarc_{k}"] = v
    if kept("conc"):
        A = joblib.load(MODELS / "conc.joblib")
        lex, W = A["lex"], re.compile(A["pattern"])
        rows = []
        for t in texts:
            ws = W.findall(t.lower())
            v = np.array([lex[x] for x in ws if x in lex], float)
            cov = len(v) / max(len(ws), 1)
            rows.append([v.mean(), np.quantile(v, 0.1), np.quantile(v, 0.9), (v < 2.5).mean(), cov] if len(v) else
                        [np.nan, np.nan, np.nan, np.nan, cov])
        r = np.array(rows)
        for j, c in enumerate(["conc_mean", "conc_q10", "conc_q90", "conc_frac_abstract", "conc_coverage"]):
            F[c] = r[:, j]
    return pd.DataFrame(F)


if __name__ == "__main__":
    eb = pd.read_parquet(EB_PARQUET, columns=["id", "clean_text"])
    fe = block_features(eb.clean_text.tolist())
    h = load_tone()
    fh = block_features(h.text.tolist())
    sx = pd.read_csv(SAMPLE_CSV, usecols=["id", "clean_text", "source"])
    sx = sx[sx.source.isin(EN_SOURCES)].reset_index(drop=True)
    fs = block_features(sx.clean_text.tolist())
    # valeurs manquantes (texte sans mot du lexique de concrétude) → médiane EmoBank
    na = {c: int(fe[c].isna().sum() + fh[c].isna().sum() + fs[c].isna().sum()) for c in fe.columns if fe[c].isna().any() or fh[c].isna().any() or fs[c].isna().any()}
    if na:
        med = fe.median()
        for d in (fe, fh, fs):
            d.fillna(med, inplace=True)
        decision(f"Phase 2 : valeurs manquantes (aucun mot du lexique dans le texte) remplacées par la médiane EmoBank : {na}")
    fe.insert(0, "id", eb.id.to_numpy()); fe.to_parquet(OUT / "eb_feats.parquet")
    fh.insert(0, "id", h.id.to_numpy()); fh["tone"] = h.tone.to_numpy(); fh["y_manual"] = h["manual speech"].astype(int).to_numpy()
    fh.to_parquet(OUT / "handeset_feats.parquet")
    fs.insert(0, "id", sx.id.to_numpy()); fs.insert(1, "source", sx.source.to_numpy()); fs.to_parquet(OUT / "sample_en_feats.parquet")
    print("tailles", fe.shape, fh.shape, fs.shape, flush=True)

    vars_ = [c for c in fe.columns if c != "id"]
    rows = []
    for c in vars_:
        ks_en = ks_2samp(fe[c], fs[c]).statistic
        rows.append({"variable": c, "bloc": c.split("_")[0], "KS EmoBank / discours EN": ks_en,
                     "KS EmoBank / HanDeSeT": ks_2samp(fe[c], fh[c]).statistic,
                     "KS EmoBank / uk_commons": ks_2samp(fe[c], fs[fs.source == "uk_commons"][c]).statistic,
                     "KS EmoBank / us_congress": ks_2samp(fe[c], fs[fs.source == "us_congress"][c]).statistic,
                     "EmoBank moy": fe[c].mean(), "EmoBank σ": fe[c].std(), "discours EN moy": fs[c].mean(), "discours EN σ": fs[c].std(),
                     "HanDeSeT moy": fh[c].mean(), "exclue (KS > 0,5)": bool(ks_en > KS_MAX)})
    tc = pd.DataFrame(rows)
    tc.to_csv(OUT / "transfer_check.csv", index=False)
    keep = {}
    for b in tc.bloc.unique():
        keep[b] = tc[(tc.bloc == b) & ~tc["exclue (KS > 0,5)"]].variable.tolist()
    excl = tc[tc["exclue (KS > 0,5)"]].variable.tolist()
    json.dump({"kept": keep, "excluded": excl}, open(OUT / "kept_vars.json", "w", encoding="utf-8"), indent=1)
    pd.set_option("display.width", 250)
    print(tc[["variable", "KS EmoBank / discours EN", "KS EmoBank / HanDeSeT", "EmoBank moy", "discours EN moy", "exclue (KS > 0,5)"]].round(3).to_string(index=False))
    print("exclues :", excl)
    progress(f"Phase 2 : {len(vars_)} variables créées ; exclues par le filtre KS > 0,5 : {len(excl)} ({', '.join(excl) or 'aucune'}) ; "
             f"gardées par bloc : { {b: len(v) for b, v in keep.items()} }")
