"""Route A de emo_fr : « pont » par les variables calculées sur la traduction anglaise (sans données externes).

    python src/emofr_routeA.py teacher    # 44 variables EMO (professeur anglais) sur 150 000 discours EN de x_train
    python src/emofr_routeA.py train      # élève : 148 variables traduites → 44 variables EMO ; validation 20 % ; KS FR/EN
    python src/emofr_routeA.py predict <in.parquet> <out.parquet>

Entrées : les 148 variables dont la ressource est la traduction anglaise d'après Features_dictionary_EN_FR.xlsx
(nrc_*, ctx_* : « English text + NRC VAD » ; glove_* : « English text + GloVe » ; en_* : « English text_en »).
Élève : CatBoost GPU, un modèle par sortie (LightGBM absent de l'environnement, téléchargement interdit),
300 arbres, lr 0,05, profondeur 6 (64 feuilles ≈ num_leaves 63). Cibles transformées : logit pour les 28
probabilités et pour emo_gneutral_* (une seule probabilité), log(x + 1e-4) pour les sommes de groupe.
"""
from __future__ import annotations

import json
import sys
import time

import joblib
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp

from emofr_common import (OUT, MODELS, DATA, EMO, GROUP_FULL, ROUTE_A_INPUTS, SEED, logit, sigmoid, decision, progress)

TEACHER = DATA / "teacherA_en150k.parquet"
EPS = 1e-4


def is_prob(c):
    return not c.startswith("emo_g") or c.startswith("emo_gneutral")


def fwd(c, v):
    return logit(v) if is_prob(c) else np.log(np.clip(v, 0, None) + EPS)


def inv(c, z):
    return sigmoid(z) if is_prob(c) else np.clip(np.exp(z) - EPS, 0, None)


def teacher():
    sys.path.insert(0, str(OUT.parents[1] / "src"))
    import annot2_features as AF
    AF.ONLY = {"emo"}
    t0 = time.time()
    d = pd.read_parquet(DATA / "xtr_en150k.parquet", columns=["id", "clean_text"])
    parts = DATA / "teacherA_parts"
    parts.mkdir(exist_ok=True)
    for i in range(0, len(d), 20_000):
        pp = parts / f"{i // 20_000:03d}.parquet"
        if pp.exists():
            continue
        f = AF.block_features(d.clean_text.iloc[i:i + 20_000].fillna("").tolist())
        assert list(f.columns) == EMO and f.notna().all().all()
        f.insert(0, "id", d.id.iloc[i:i + 20_000].to_numpy())
        f.to_parquet(pp, index=False)
        print(f"  {i + len(f)} discours ({time.time() - t0:.0f} s)", flush=True)
    out = pd.concat([pd.read_parquet(p) for p in sorted(parts.glob("*.parquet"))], ignore_index=True)
    assert len(out) == len(d) and (out.id.to_numpy() == d.id.to_numpy()).all()
    out.to_parquet(TEACHER, index=False)
    progress(f"Route A, étape 1 : professeur EMO (block_features, bloc emo) calculé sur 150 000 discours EN de x_train ({time.time() - t0:.0f} s).")


def fit_one(X, z, Xv=None):
    from catboost import CatBoostRegressor
    m = CatBoostRegressor(iterations=300, learning_rate=0.05, depth=6, loss_function="RMSE", task_type="GPU", devices="0",
                          random_seed=SEED % 100_000, verbose=False, border_count=128)
    m.fit(X, z)
    return m


def train():
    t0 = time.time()
    x = pd.read_parquet(DATA / "xtr_en150k.parquet", columns=["id"] + ROUTE_A_INPUTS)
    y = pd.read_parquet(TEACHER)
    assert (x.id.to_numpy() == y.id.to_numpy()).all()
    X = x[ROUTE_A_INPUTS].to_numpy(np.float32)
    json.dump({"n_inputs": len(ROUTE_A_INPUTS), "inputs": ROUTE_A_INPUTS,
               "rule": "ressource = traduction anglaise d'après Features_dictionary_EN_FR.xlsx (English text + NRC VAD / GloVe / text_en)",
               "excluded": "native_*, longueurs, ponctuation, negation_word_fraction (texte d'origine)"},
              open(OUT / "routeA_inputs.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    n = len(X)
    perm = np.random.default_rng(SEED).permutation(n)
    va, tr = np.sort(perm[: n // 5]), np.sort(perm[n // 5:])
    rows, models = [], {}
    for c in EMO:
        v = y[c].to_numpy(np.float64)
        z = fwd(c, v)
        m = fit_one(X[tr], z[tr])
        p = inv(c, m.predict(X[va]))
        r = np.corrcoef(p, v[va])[0, 1]
        r2 = 1 - ((v[va] - p) ** 2).sum() / ((v[va] - v[va].mean()) ** 2).sum()
        rows.append({"variable": c, "Pearson": r, "R2": r2, "moy vrai": v[va].mean(), "moy prédit": p.mean(), "σ vrai": v[va].std(), "σ prédit": p.std()})
        print(f"  {c:28s} r {r:.3f} R² {r2:.3f} ({time.time() - t0:.0f} s)", flush=True)
    val = pd.DataFrame(rows)
    val.to_csv(OUT / "routeA_validation.csv", index=False)
    # refit sur les 150 000 discours
    for c in EMO:
        models[c] = fit_one(X, fwd(c, y[c].to_numpy(np.float64)))
    joblib.dump({"inputs": ROUTE_A_INPUTS, "models": models}, MODELS / "routeA_catboost.joblib")
    print(f"refit terminé ({time.time() - t0:.0f} s)", flush=True)
    # contrôle de transfert : KS des entrées entre discours FR et EN de x_train
    fr = pd.read_parquet(DATA / "xtr_fr20k.parquet", columns=ROUTE_A_INPUTS)
    ks = pd.DataFrame([{"variable": c, "famille": c.split("_")[0], "KS FR / EN": ks_2samp(fr[c], x[c]).statistic} for c in ROUTE_A_INPUTS])
    ks.to_csv(OUT / "routeA_input_ks.csv", index=False)
    g = val.set_index("variable")
    summ = {"n_train": int(len(tr)), "n_val": int(len(va)),
            "median_pearson_44": float(val.Pearson.median()), "median_r2_44": float(val.R2.median()),
            **{f"r2_{c}": float(g.loc[c, "R2"]) for c in GROUP_FULL}, **{f"pearson_{c}": float(g.loc[c, "Pearson"]) for c in GROUP_FULL},
            "median_r2_groups": float(np.median([g.loc[c, "R2"] for c in GROUP_FULL])),
            "median_pearson_groups": float(np.median([g.loc[c, "Pearson"] for c in GROUP_FULL])),
            "ks_inputs_median": float(ks["KS FR / EN"].median()),
            "ks_inputs_median_by_family": ks.groupby("famille")["KS FR / EN"].median().round(3).to_dict()}
    summ["pass"] = bool(summ["median_r2_groups"] >= 0.3)
    summ["ks_warning"] = bool(summ["ks_inputs_median"] > 0.3)
    json.dump(summ, open(OUT / "routeA_validation.json", "w"), indent=1)
    print(val.round(3).to_string(index=False))
    print(json.dumps(summ, indent=1), flush=True)
    progress(f"Route A, étape 2 : élève CatBoost (148 → 44) ; validation 20 % ({len(va)} discours EN) R² médian groupes "
             f"{summ['median_r2_groups']:.3f}, Pearson médian 44 {summ['median_pearson_44']:.3f} → {'PASSE' if summ['pass'] else 'ÉCHOUE'} ; "
             f"KS médian des entrées FR/EN {summ['ks_inputs_median']:.3f}{' (> 0,3 : pont moins fiable pour le français)' if summ['ks_warning'] else ''} "
             f"({time.time() - t0:.0f} s).")


_A = None


def predict_frame(x: pd.DataFrame) -> pd.DataFrame:
    global _A
    if _A is None:
        _A = joblib.load(MODELS / "routeA_catboost.joblib")
    X = x[_A["inputs"]].to_numpy(np.float32)
    return pd.DataFrame({c: inv(c, m.predict(X)) for c, m in _A["models"].items()})[EMO]


def predict(src, dst):
    x = pd.read_parquet(src, columns=["id"] + ROUTE_A_INPUTS)
    f = predict_frame(x)
    f.insert(0, "id", x.id.to_numpy())
    f.to_parquet(dst, index=False)
    print(f"écrit {dst} : {len(f)}", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "teacher":
        teacher()
    elif cmd == "train":
        decision("Route A : élève CatBoost GPU (un modèle par sortie, 300 arbres, lr 0,05, profondeur 6) au lieu de LightGBM, "
                 "absent du venv (installation = téléchargement, interdit). Cibles : logit pour les 28 probabilités et emo_gneutral_*, "
                 "log(x + 1e-4) pour les 12 autres variables de groupe (sommes de probabilités). Modèle final réentraîné sur les "
                 "150 000 discours après la validation 80/20.")
        train()
    elif cmd == "predict":
        predict(sys.argv[2], sys.argv[3])
