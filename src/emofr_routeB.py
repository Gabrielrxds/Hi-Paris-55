"""Route B de emo_fr : annotateur EMO français natif, appris sur Europarl en-fr (traductions humaines).

    python src/emofr_routeB.py europarl    # filtre, dédoublonne, découpe (blocs contigus), professeur EN sur les phrases
    python src/emofr_routeB.py student     # TF-IDF FR + Ridge multi-sorties sur logit(p) (GPU, gradient conjugué), validation, recalage
    python src/emofr_routeB.py speeches <in.parquet> <out.parquet>   # 44 variables EMO de discours FR (texte entier + phrases)

Professeur : outputs/annot_v2/models/emo.joblib (GoEmotions, anglais), appliqué au côté ANGLAIS de chaque paire.
Élève : TF-IDF mots 1–2 + char_wb 2–5 sur le côté FRANÇAIS, Ridge à 28 sorties (logit des probabilités du professeur).
Recalage : correspondance de quantiles élève → professeur, ajustée sur le test Europarl uniquement.
"""
from __future__ import annotations

import json
import sys
import time

import joblib
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

from emofr_common import (OUT, MODELS, DATA, EUROPARL, EMO_JOBLIB, EMOTIONS, SENT_GROUPS, SEED, transform, n_words, norm_apos,
                          split_sentences_fr, sentence_table_fr, emo_from_probs, logit, sigmoid, decision, progress, avail_gb)

N_TRAIN = 250_000  # sous-échantillon d'entraînement (dont 10 % de validation interne pour alpha)
N_VOCAB_EP = 150_000  # phrases Europarl FR pour ajuster le vocabulaire / l'IDF (en plus de 50 000 phrases FR de x_train)
ALPHAS = (1.0, 3.0, 10.0)
QGRID = np.linspace(0, 1, 2001)
GROUPS = list(SENT_GROUPS)


def teacher_probs(texts, A, chunk=20_000):
    out = []
    for i in range(0, len(texts), chunk):
        X = transform(A["vec"], texts[i:i + chunk])
        out.append(np.column_stack([m.predict_proba(X)[:, 1] for m in A["models"]]).astype(np.float32))
    return np.vstack(out)


def europarl():
    t0 = time.time()
    tab = pq.read_table(EUROPARL).column("translation").combine_chunks()
    en = tab.field("en").to_pylist()
    fr = tab.field("fr").to_pylist()
    del tab
    n0 = len(en)
    en = [norm_apos(s) if s else "" for s in en]
    fr = [norm_apos(s) if s else "" for s in fr]
    ne = np.fromiter((n_words(s) for s in en), int, n0)
    nf = np.fromiter((n_words(s) for s in fr), int, n0)
    keep = (ne >= 3) & (ne <= 80) & (nf >= 3) & (nf <= 80)
    df = pd.DataFrame({"row": np.arange(n0)[keep], "en": np.array(en, object)[keep], "fr": np.array(fr, object)[keep]})
    del en, fr
    n1 = len(df)
    df = df.drop_duplicates("fr", keep="first").reset_index(drop=True)
    n2 = len(df)
    n_test = int(round(0.05 * n2))
    df["split"] = "pool"
    df.loc[n2 - n_test:, "split"] = "test"
    rng = np.random.default_rng(SEED)
    pool = np.flatnonzero(df.split.to_numpy() == "pool")
    tr = rng.choice(pool, N_TRAIN, replace=False)
    df.loc[tr, "split"] = "train"
    sub = df[df.split.isin(["train", "test"])].reset_index(drop=True)
    print(f"Europarl : {n0} paires → {n1} (3–80 mots) → {n2} (dédoublonnées FR) ; train {N_TRAIN}, test {n_test} "
          f"({time.time() - t0:.0f} s, RAM dispo {avail_gb():.1f} Go)", flush=True)
    A = joblib.load(EMO_JOBLIB)
    P = teacher_probs(sub.en.tolist(), A)
    print(f"professeur EN : {P.shape} ({time.time() - t0:.0f} s)", flush=True)
    for j, e in enumerate(EMOTIONS):
        sub[f"t_{e}"] = P[:, j]
    sub.to_parquet(DATA / "europarl_teacher.parquet", index=False)
    stats = {"pairs_raw": n0, "pairs_3_80": n1, "pairs_dedup_fr": n2, "train": N_TRAIN, "test": n_test,
             "test_first_row": int(df.row.iloc[n2 - n_test])}
    json.dump(stats, open(OUT / "routeB_europarl.json", "w"), indent=1)
    decision(f"Route B : Europarl filtré à 3–80 mots des deux côtés (mots = regex `\\w+(?:'\\w+)?`, après normalisation des apostrophes "
             f"des deux côtés : l'anglais d'Europarl est aussi tokenisé, « minute' s »), dédoublonné sur le français (première occurrence gardée). "
             f"Test = derniers 5 % des lignes restantes ({n_test}). Entraînement = {N_TRAIN} paires tirées au hasard dans les 95 % restants "
             f"(graine 20261129) — sous-échantillon imposé par la RAM disponible (≈ 2,6 Go libres).")
    progress(f"Route B, étape 1 : Europarl {stats} ; professeur EN calculé ({time.time() - t0:.0f} s).")


# --------------------------------------------------------------------------- #
# Ridge multi-sorties sur GPU : gradient conjugué par colonne sur (XᵀX + αI) W = XᵀY
# --------------------------------------------------------------------------- #
def to_gpu_chunks(X, chunk=25_000):
    import torch
    out = []
    for i in range(0, X.shape[0], chunk):
        xk = X[i:i + chunk]
        xt = xk.T.tocsr()
        def t(m):
            return torch.sparse_csr_tensor(torch.from_numpy(m.indptr.astype(np.int32)), torch.from_numpy(m.indices.astype(np.int32)),
                                           torch.from_numpy(m.data.astype(np.float32)), size=m.shape, device="cuda")
        out.append((t(xk), t(xt)))
    return out


def ridge_cg(chunks, Y, alpha, W0=None, tol=1e-5, max_iter=800):
    """Y : torch (n × k) sur GPU, découpé comme chunks. Colonne constante incluse dans X (intercept quasi non pénalisé)."""
    import torch
    rows = [c[0].shape[0] for c in chunks]
    Ys = torch.split(Y, rows)
    def AtA(P):
        acc = alpha * P
        for xk, xt in chunks:
            acc = acc + xt @ (xk @ P)
        return acc
    B = sum(xt @ yk for (xk, xt), yk in zip(chunks, Ys))
    W = torch.zeros_like(B) if W0 is None else W0.clone()
    R = B - AtA(W)
    P = R.clone()
    rs = (R * R).sum(0)
    b2 = (B * B).sum(0)
    for it in range(max_iter):
        AP = AtA(P)
        a = rs / (P * AP).sum(0)
        W += a * P
        R -= a * AP
        rs_new = (R * R).sum(0)
        if torch.sqrt(rs_new / b2).max() < tol:
            break
        P = R + (rs_new / rs) * P
        rs = rs_new
    return W, it + 1, float(torch.sqrt(rs_new / b2).max())


def predict_lin(vec, W, texts, chunk=20_000):
    from scipy.sparse import hstack, csr_matrix
    out = []
    for i in range(0, len(texts), chunk):
        X = transform(vec, texts[i:i + chunk])
        X = hstack([X, csr_matrix(np.ones((X.shape[0], 1), np.float32))]).tocsr()
        out.append(np.asarray(X @ W, dtype=np.float64))
    return np.vstack(out)


def pearson_cols(a, b):
    a = a - a.mean(0); b = b - b.mean(0)
    return (a * b).sum(0) / np.sqrt((a * a).sum(0) * (b * b).sum(0))


def group_sums(P):
    return np.column_stack([P[:, [EMOTIONS.index(e) for e in SENT_GROUPS[g]]].sum(1) for g in GROUPS])


def student():
    import torch
    from scipy.sparse import hstack, csr_matrix
    from sklearn.feature_extraction.text import TfidfVectorizer
    t0 = time.time()
    df = pd.read_parquet(DATA / "europarl_teacher.parquet")
    tcols = [f"t_{e}" for e in EMOTIONS]
    tr = df[df.split == "train"].reset_index(drop=True)
    te = df[df.split == "test"].reset_index(drop=True)
    # vocabulaire / IDF : 150 000 phrases FR Europarl (train) + 50 000 phrases FR de discours x_train (non étiquetées)
    rng = np.random.default_rng(SEED)
    ep_voc = tr.fr.to_numpy()[rng.choice(len(tr), N_VOCAB_EP, replace=False)].tolist()
    sp = pd.read_parquet(DATA / "xtr_fr50k_text.parquet").clean_text.fillna("").tolist()
    sents = [s for t in sp for s in split_sentences_fr(norm_apos(t)) if n_words(s) >= 3]
    sp_voc = [sents[i] for i in rng.choice(len(sents), min(50_000, len(sents)), replace=False)]
    wv = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, min_df=3, max_features=150_000, dtype=np.float32,
                         token_pattern=r"(?u)\b\w+(?:'\w+)?\b")
    cv = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True, min_df=3, max_features=150_000, dtype=np.float32)
    wv.fit(ep_voc + sp_voc); cv.fit(ep_voc + sp_voc)
    vec = (wv, cv)
    print(f"vocabulaire : {len(wv.vocabulary_)} mots + {len(cv.vocabulary_)} n-grammes ({time.time() - t0:.0f} s, RAM {avail_gb():.1f} Go)", flush=True)
    decision(f"Route B : vocabulaire et IDF ajustés sur {N_VOCAB_EP} phrases FR d'Europarl (train) + {len(sp_voc)} phrases FR (≥ 3 mots) "
             "découpées dans 50 000 discours FR de x_train, et non sur tout Europarl (RAM). Le token_pattern du mot reprend celui "
             "de l'annotateur anglais sans la règle « n't ».")
    del ep_voc, sp_voc, sents, sp

    def build(texts):
        X = transform(vec, texts)
        return hstack([X, csr_matrix(np.ones((X.shape[0], 1), np.float32))]).tocsr()

    n = len(tr)
    nv = n // 10
    perm = np.random.default_rng(SEED + 1).permutation(n)
    tr = tr.iloc[perm].reset_index(drop=True)  # validation interne = 10 % premiers après permutation
    Ytr = logit(tr[tcols].to_numpy(np.float64)).astype(np.float32)
    ymu = Ytr.mean(0)
    texts = tr.fr.tolist()
    Xv = build(texts[:nv])
    ch, nnz = [], Xv.nnz
    for i in range(nv, n, 25_000):  # construit directement sur le GPU, morceau par morceau (RAM)
        xk = build(texts[i:i + 25_000]); nnz += xk.nnz
        ch += to_gpu_chunks(xk)
        del xk
    print(f"X train : {n} × {Xv.shape[1]}, nnz {nnz / 1e6:.0f} M ({time.time() - t0:.0f} s, RAM {avail_gb():.1f} Go)", flush=True)
    Yg = torch.tensor(Ytr[nv:] - ymu, device="cuda")
    res, W = {}, None
    for a in ALPHAS:
        W, nit, rr = ridge_cg(ch, Yg, a, W0=W)
        pv = np.asarray(Xv @ W.cpu().numpy(), np.float64) + ymu
        r = pearson_cols(pv, Ytr[:nv].astype(np.float64))
        res[a] = float(np.mean(r))
        print(f"  alpha {a} : {nit} itérations (résidu {rr:.1e}), Pearson logit moyen (val. interne) {res[a]:.4f} ({time.time() - t0:.0f} s)", flush=True)
    best = max(res, key=res.get)
    ch = to_gpu_chunks(Xv) + ch  # refit sur les n paires (validation interne incluse)
    del Yg, Xv
    W, nit, rr = ridge_cg(ch, torch.tensor(Ytr - ymu, device="cuda"), best, W0=W)
    W = W.cpu().numpy()
    W[-1] += ymu  # intercept porté par la colonne constante
    del ch
    torch.cuda.empty_cache()
    print(f"refit alpha {best} sur {n} : {nit} itérations ({time.time() - t0:.0f} s)", flush=True)

    Zs = predict_lin(vec, W, te.fr.tolist())
    Pt = te[tcols].to_numpy(np.float64)
    Ps_raw = sigmoid(Zs)
    # recalage par correspondance de quantiles (élève → professeur), test Europarl uniquement
    qmap = {"grid": QGRID, "src": np.quantile(Zs, QGRID, axis=0), "dst": np.quantile(Pt, QGRID, axis=0)}
    Ps = apply_qmap(qmap, Zs)
    joblib.dump(qmap, MODELS / "routeB_quantile_map.joblib")
    joblib.dump({"vec": vec, "W": W.astype(np.float32), "alpha": best, "emotions": EMOTIONS}, MODELS / "routeB_student.joblib", compress=3)
    joblib.dump(qmap, OUT / "routeB_quantile_map.joblib")
    rows = []
    for j, e in enumerate(EMOTIONS):
        rows.append({"cible": e, "Pearson brut": pearson_cols(Ps_raw[:, [j]], Pt[:, [j]])[0], "Pearson recalé": pearson_cols(Ps[:, [j]], Pt[:, [j]])[0],
                     "Pearson logit": pearson_cols(Zs[:, [j]], logit(Pt[:, [j]]))[0], "moy prof": Pt[:, j].mean(), "moy élève recalé": Ps[:, j].mean(),
                     "σ prof": Pt[:, j].std(), "σ élève brut": Ps_raw[:, j].std(), "σ élève recalé": Ps[:, j].std()})
    Gt, Gr, Gs = group_sums(Pt), group_sums(Ps_raw), group_sums(Ps)
    for k, g in enumerate(GROUPS):
        rows.append({"cible": f"g{g}", "Pearson brut": pearson_cols(Gr[:, [k]], Gt[:, [k]])[0], "Pearson recalé": pearson_cols(Gs[:, [k]], Gt[:, [k]])[0],
                     "Pearson logit": np.nan, "moy prof": Gt[:, k].mean(), "moy élève recalé": Gs[:, k].mean(),
                     "σ prof": Gt[:, k].std(), "σ élève brut": Gr[:, k].std(), "σ élève recalé": Gs[:, k].std()})
    val = pd.DataFrame(rows)
    val.to_csv(OUT / "routeB_validation.csv", index=False)
    g = val.set_index("cible")
    ok = bool(g.loc["gpositive", "Pearson recalé"] >= 0.5 and g.loc["gnegative", "Pearson recalé"] >= 0.5)
    summ = {"alpha_scores": {str(k): v for k, v in res.items()}, "alpha": best, "n_train": n, "n_test": len(te),
            "median_pearson_28_recale": float(val["Pearson recalé"][:28].median()), "median_pearson_28_brut": float(val["Pearson brut"][:28].median()),
            **{f"pearson_g{gg}_recale": float(g.loc[f"g{gg}", "Pearson recalé"]) for gg in GROUPS},
            **{f"pearson_g{gg}_brut": float(g.loc[f"g{gg}", "Pearson brut"]) for gg in GROUPS}, "pass": ok}
    json.dump(summ, open(OUT / "routeB_validation.json", "w"), indent=1)
    pd.set_option("display.width", 250)
    print(val.round(3).to_string(index=False))
    print(json.dumps(summ, indent=1), flush=True)
    progress(f"Route B, étape 2 : élève FR (alpha {best}) ; test Europarl ({len(te)} phrases) Pearson recalé gpositive "
             f"{summ['pearson_gpositive_recale']:.3f}, gnegative {summ['pearson_gnegative_recale']:.3f}, médiane 28 émotions "
             f"{summ['median_pearson_28_recale']:.3f} → {'PASSE' if ok else 'ÉCHOUE'} ({time.time() - t0:.0f} s).")


def apply_qmap(qmap, Z):
    out = np.empty_like(Z, dtype=np.float64)
    for j in range(Z.shape[1]):
        src, dst = qmap["src"][:, j], qmap["dst"][:, j]
        # quantiles de la source strictement croissants (sinon interp ambigu) : léger décalage
        src = np.maximum.accumulate(src + np.arange(len(src)) * 1e-12)
        out[:, j] = np.interp(Z[:, j], src, dst)
    return out


_STUDENT = None


def load_student():
    global _STUDENT
    if _STUDENT is None:
        _STUDENT = (joblib.load(MODELS / "routeB_student.joblib"), joblib.load(MODELS / "routeB_quantile_map.joblib"))
    return _STUDENT


def speech_features(texts, chunk=20_000):
    S, qmap = load_student()
    parts = []
    for i in range(0, len(texts), chunk):
        tx, flat, owner, _ = sentence_table_fr(texts[i:i + chunk])
        pf = apply_qmap(qmap, predict_lin(S["vec"], S["W"], tx))
        ps = apply_qmap(qmap, predict_lin(S["vec"], S["W"], flat))
        parts.append(emo_from_probs(pf, ps, owner, len(tx)))
    return pd.concat(parts, ignore_index=True)


def speeches(src, dst):
    t0 = time.time()
    d = pd.read_parquet(src, columns=["id", "clean_text"])
    f = speech_features(d.clean_text.fillna("").tolist())
    assert f.notna().all().all() and len(f) == len(d)
    f.insert(0, "id", d.id.to_numpy())
    f.to_parquet(dst, index=False)
    print(f"écrit {dst} : {len(f)} discours ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "europarl":
        europarl()
    elif cmd == "student":
        student()
    elif cmd == "speeches":
        speeches(sys.argv[2], sys.argv[3])
