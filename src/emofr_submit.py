"""Soumission emo_fr (NE PAS soumettre) : un seul changement contre outputs/submission_annot2_emo.csv (0,59).

    python src/emofr_submit.py feats     # 44 variables EMO des discours FR de x_test (route retenue dans choice.json)
    python src/emofr_submit.py write     # valence FR = TabM +EMO (15 modèles de outputs/annot_v2/submit/emo/), contrôles

Valence EN et arousal : recopiées telles quelles de outputs/submission_annot2_emo.csv.
Valence FR : mêmes 15 modèles TabM 214 + EMO que la valence EN de la soumission EMO (mêmes poids, aucun recalage
supplémentaire — la soumission EMO n'en applique pas), avec les 44 variables EMO estimées par la route retenue.
"""
from __future__ import annotations

import json
import sys

import numpy as np
import pandas as pd

from emofr_common import ROOT, OUT, DATA, FEATURES, EMO, EN_SOURCES, FR_SOURCES, Y_ZERO, progress


def route():
    return json.load(open(OUT / "choice.json"))["route"]


def fr_emo(x: pd.DataFrame, r: str) -> pd.DataFrame:
    """44 variables EMO pour des discours FR (x : clean_text + 148 entrées de la route A)."""
    import emofr_routeA as RA
    import emofr_routeB as RB
    if r == "A":
        return RA.predict_frame(x)
    if r == "B":
        return RB.speech_features(x.clean_text.fillna("").tolist())
    if r == "AB":
        a = RA.predict_frame(x)
        b = RB.speech_features(x.clean_text.fillna("").tolist())
        return (a + b) / 2
    raise ValueError(f"route {r} : pas de soumission (NO-GO)")


def feats():
    import emofr_routeA as RA
    r = route()
    x = pd.read_parquet(DATA / "xte_fr.parquet")
    cache_b = DATA / "xte_fr_routeB.parquet"  # calculé à l'avance par `emofr_routeB.py speeches` (même fonction)
    if r in ("B", "AB") and cache_b.exists():
        b = pd.read_parquet(cache_b)
        assert (b.id.to_numpy() == x.id.to_numpy()).all()
        b = b[EMO].reset_index(drop=True)
        f = b if r == "B" else (RA.predict_frame(x) + b) / 2
    else:
        f = fr_emo(x, r)
    assert list(f.columns) == EMO and f.notna().all().all() and len(f) == len(x)
    f.insert(0, "id", x.id.to_numpy())
    f.to_parquet(DATA / f"xte_fr_emo_{r}.parquet", index=False)
    print(f"variables EMO FR x_test (route {r}) : {f.shape}", flush=True)


def write():
    from annot2_submit import load, ens
    r = route()
    x = pd.read_parquet(DATA / "xte_fr.parquet")
    f = pd.read_parquet(DATA / f"xte_fr_emo_{r}.parquet")
    assert (f.id.to_numpy() == x.id.to_numpy()).all()
    xf = np.hstack([x[FEATURES].to_numpy(np.float64), f[EMO].to_numpy(np.float64)])
    v_fr = np.clip(ens(load("emo"), xf), 0, 1)

    old = pd.read_csv(ROOT / "outputs" / "submission_annot2_emo.csv")
    tmpl = pd.read_csv(Y_ZERO)
    src = pd.read_parquet(ROOT / "outputs" / "teacher_optuna_test.parquet", columns=["id", "source"])
    src["id"] = src.id.astype(np.int64)
    assert len(old) == len(tmpl) == len(src) == 372_812
    assert (old.id.to_numpy() == tmpl.id.to_numpy()).all() and (src.id.to_numpy() == tmpl.id.to_numpy()).all()
    is_fr = src.source.isin(FR_SOURCES).to_numpy()
    assert (src.source.isin(EN_SOURCES).to_numpy() == ~is_fr).all()
    pos = pd.Series(np.arange(len(old)), index=old.id.to_numpy())
    idx = pos.reindex(x.id.to_numpy()).to_numpy()
    assert not np.isnan(idx).any() and is_fr[idx.astype(int)].all() and len(idx) == is_fr.sum()
    sub = old.copy()
    sub.loc[idx.astype(int), "valence_chunks_weighted_mean"] = v_fr
    # contrôles (règle de l'équipe)
    assert list(sub.columns) == list(tmpl.columns) and len(sub) == 372_812
    assert (sub.id.to_numpy() == tmpl.id.to_numpy()).all() and sub.notna().all().all()
    assert sub.iloc[:, 1:].ge(0).all().all() and sub.iloc[:, 1:].le(1).all().all()
    assert np.array_equal(sub.arousal_chunks_weighted_mean.to_numpy(), old.arousal_chunks_weighted_mean.to_numpy())
    assert np.array_equal(sub.valence_chunks_weighted_mean.to_numpy()[~is_fr], old.valence_chunks_weighted_mean.to_numpy()[~is_fr])
    dst = OUT / "submission_emo_fr.csv"
    assert not dst.exists(), f"{dst} existe déjà : ne pas écraser"
    sub.to_csv(dst, index=False)
    o_fr, n_fr = old.valence_chunks_weighted_mean.to_numpy()[is_fr], sub.valence_chunks_weighted_mean.to_numpy()[is_fr]
    o_en, n_en = old.valence_chunks_weighted_mean.to_numpy()[~is_fr], sub.valence_chunks_weighted_mean.to_numpy()[~is_fr]
    by_src = {}
    for s in FR_SOURCES:
        m = (src.source == s).to_numpy()
        by_src[s] = {"mean_old": float(old.valence_chunks_weighted_mean[m].mean()), "mean_new": float(sub.valence_chunks_weighted_mean[m].mean()),
                     "std_old": float(old.valence_chunks_weighted_mean[m].std()), "std_new": float(sub.valence_chunks_weighted_mean[m].std()),
                     "corr": float(np.corrcoef(old.valence_chunks_weighted_mean[m], sub.valence_chunks_weighted_mean[m])[0, 1])}
    stats = {"route": r, "n_fr_changed": int(is_fr.sum()), "n_en": int((~is_fr).sum()),
             "FR_mean_old": float(o_fr.mean()), "FR_mean_new": float(n_fr.mean()), "FR_std_old": float(o_fr.std()), "FR_std_new": float(n_fr.std()),
             "FR_std_change_pct": float(100 * (n_fr.std() / o_fr.std() - 1)), "FR_corr_old_new": float(np.corrcoef(o_fr, n_fr)[0, 1]),
             "EN_mean_old": float(o_en.mean()), "EN_mean_new": float(n_en.mean()), "EN_std_old": float(o_en.std()), "EN_std_new": float(n_en.std()),
             "EN_identical": bool(np.array_equal(o_en, n_en)), "arousal_identical": True,
             "all_std_old": float(old.valence_chunks_weighted_mean.std()), "all_std_new": float(sub.valence_chunks_weighted_mean.std()),
             "all_corr_old_new": float(np.corrcoef(old.valence_chunks_weighted_mean, sub.valence_chunks_weighted_mean)[0, 1]),
             "by_source": by_src, "file": str(dst.relative_to(ROOT))}
    stats["FR_std_warning_25pct"] = bool(abs(stats["FR_std_change_pct"]) > 25)
    json.dump(stats, open(OUT / "submission_check.json", "w"), indent=1)
    print(json.dumps(stats, indent=1))
    progress(f"Soumission écrite (NON soumise) : {dst.name} ; route {r} ; valence FR σ {stats['FR_std_old']:.4f} → {stats['FR_std_new']:.4f} "
             f"({stats['FR_std_change_pct']:+.0f} %), corr. ancienne/nouvelle {stats['FR_corr_old_new']:.3f} ; EN identiques : {stats['EN_identical']}.")


if __name__ == "__main__":
    {"feats": feats, "write": write}[sys.argv[1]]()
