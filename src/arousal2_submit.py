"""arousal_v2 : fichier de soumission où SEUL l'arousal change (NE PAS soumettre).

    teammate_tabm/.venv/Scripts/python src/arousal2_submit.py train     # 15 modèles de plis de la variante retenue (choice.json)
    teammate_tabm/.venv/Scripts/python src/arousal2_submit.py predict   # arousal x_test (372 812)
    teammate_tabm/.venv/Scripts/python src/arousal2_submit.py write     # soumission + asserts + descriptif

choice.json : {"variant": ..., "config_file": null | chemin JSON, "tag": ...}
Valence : recopiée à l'identique de outputs/submit_emoneg/submission_emoneg_fr.csv (0,60).
Arousal : moyenne des 15 modèles de plis × 8 têtes (CPU), variables disponibles en FR et EN uniquement.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import arousal2_common as C  # noqa: E402

SUB_060 = C.SE / "submission_emoneg_fr.csv"


def choice():
    """choice.json par défaut ; variable d'environnement AROUSAL2_CHOICE = autre fichier (ex. choice_repli_emo_default.json)."""
    import os
    return json.load(open(C.OUT / os.environ.get("AROUSAL2_CHOICE", "choice.json")))


def models_dir():
    return C.OUT / f"models_{choice()['tag']}"


def load_models(d=None):
    import torch
    import optuna_emoneg_lib as L
    ms = []
    for p in sorted(Path(d or models_dir()).glob("fold_*_seed_*.pt")):
        ck = torch.load(p, weights_only=True, map_location="cpu")
        m = L.create_model(len(ck["features"]), L.Configuration(**ck["configuration"]), ck["seed"])
        m.load_state_dict(ck["state_dict"]); m.eval()
        ms.append((m, ck))
    assert len(ms) == 15, len(ms)
    assert all(ck["features"] == ms[0][1]["features"] for _, ck in ms)
    return ms


def ens(ms, x, bs=8192):
    """Moyenne des 15 × 8 têtes sur CPU (même calcul pour la soumission et l'inférence en direct)."""
    import torch
    torch.set_num_threads(4)
    out = []
    for m, ck in ms:
        z = torch.tensor((x - np.asarray(ck["input_mean"])) / np.asarray(ck["input_scale"]), dtype=torch.float32)
        with torch.no_grad():
            h = torch.cat([m(b).squeeze(-1) for b in z.split(bs)]).numpy()
        out.append(h * ck["target_scale"] + ck["target_mean"])
    return np.concatenate(out, axis=1).mean(1)


def cmd_train():
    import arousal2_cv as CV
    ch = choice()
    assert not CV.en_only(ch["variant"]), "variante avec un bloc anglais seulement : interdit pour le modèle final"
    cfg = json.load(open(C.ROOT / ch["config_file"])) if ch.get("config_file") else None
    r = CV.run(ch["variant"], cfg, save_models=True, tag=ch["tag"])
    ref = C.OUT / "runs" / f"oof_{ch['ref_run']}.parquet" if ch.get("ref_run") else None
    if ref and ref.exists():
        a = pd.read_parquet(ref).pred.to_numpy(); b = pd.read_parquet(C.OUT / "runs" / f"oof_{ch['tag']}.parquet").pred.to_numpy()
        r["corr_OOF_vs_ref_run"] = float(np.corrcoef(a, b)[0, 1])
    json.dump(r, open(C.OUT / f"train_{ch['tag']}.json", "w"), indent=1)
    C.progress(f"modèles finaux {ch['tag']} : CCC OOF arousal {r['OOF_CCC']:.4f} ; corrélation OOF avec la run d'évaluation "
               f"{r.get('corr_OOF_vs_ref_run', float('nan')):.4f}")


def xtest_matrix(cols):
    blk = pd.read_parquet(C.DATA / "xtest_blocks.parquet")
    parts = []
    for ch in pd.read_csv(C.X_TEST, usecols=["id"] + C.FEATURES, chunksize=100_000, dtype={c: np.float64 for c in C.FEATURES}):
        parts.append(ch)
    x = pd.concat(parts, ignore_index=True)
    assert (x.id.to_numpy() == blk.id.to_numpy()).all()
    full = pd.concat([x, blk.drop(columns="id")], axis=1)
    assert full[cols].notna().all().all()
    return full


def cmd_predict():
    t0 = time.time()
    ms = load_models()
    cols = ms[0][1]["features"]
    full = xtest_matrix(cols)
    a = ens(ms, full[cols].to_numpy(np.float64))
    pd.DataFrame({"id": full.id, "source": full.source, "arousal": a}).to_parquet(C.OUT / f"xtest_arousal_{choice()['tag']}.parquet", index=False)
    C.progress(f"arousal x_test prédit ({len(a)} lignes, {len(cols)} variables, {time.time() - t0:.0f} s)")


def cmd_write():
    tmpl = pd.read_csv(C.Y_ZERO)
    old = pd.read_csv(SUB_060)
    P = pd.read_parquet(C.OUT / f"xtest_arousal_{choice()['tag']}.parquet").set_index("id").reindex(tmpl.id)
    assert len(tmpl) == len(old) == 372_812 and P.arousal.notna().all()
    assert (old.id.to_numpy() == tmpl.id.to_numpy()).all()
    sub = pd.DataFrame({"id": tmpl.id, "valence_chunks_weighted_mean": old.valence_chunks_weighted_mean.to_numpy(),
                        "arousal_chunks_weighted_mean": np.clip(P.arousal.to_numpy(), 0, 1)})
    assert list(sub.columns) == list(tmpl.columns) and len(sub) == 372_812
    assert (sub.id.to_numpy() == tmpl.id.to_numpy()).all() and sub.notna().all().all()
    assert sub.iloc[:, 1:].ge(0).all().all() and sub.iloc[:, 1:].le(1).all().all()
    assert np.array_equal(sub.valence_chunks_weighted_mean.to_numpy(), old.valence_chunks_weighted_mean.to_numpy())
    dst = C.OUT / choice()["submission"]
    assert not dst.exists(), f"{dst} existe déjà : ne pas écraser"
    sub.to_csv(dst, index=False)
    back = pd.read_csv(dst)
    assert np.array_equal(back.valence_chunks_weighted_mean.to_numpy(), old.valence_chunks_weighted_mean.to_numpy())
    assert np.allclose(back.arousal_chunks_weighted_mean.to_numpy(), sub.arousal_chunks_weighted_mean.to_numpy(), atol=1e-15)
    xt = pd.read_csv(C.X_TEST, usecols=["id", "source", "exclamation_present"])
    assert (xt.id.to_numpy() == tmpl.id.to_numpy()).all() and (P.source.to_numpy() == xt.source.to_numpy()).all()
    a_new, a_old = sub.arousal_chunks_weighted_mean.to_numpy(), old.arousal_chunks_weighted_mean.to_numpy()
    ex = xt.exclamation_present.to_numpy() > 0
    groups = {"EN": xt.source.isin(C.EN_SOURCES).to_numpy(), "FR": xt.source.isin(C.FR_SOURCES).to_numpy(),
              **{s: (xt.source == s).to_numpy() for s in C.EN_SOURCES + C.FR_SOURCES}, "tout": np.ones(len(sub), bool)}
    rows, flags = [], []
    for g, m in groups.items():
        r = {"groupe": g, "n": int(m.sum()), "moy_nouveau": a_new[m].mean(), "sigma_nouveau": a_new[m].std(),
             "moy_ancien": a_old[m].mean(), "sigma_ancien": a_old[m].std(),
             "delta_sigma_pct": 100 * (a_new[m].std() / a_old[m].std() - 1), "corr_ancien": np.corrcoef(a_new[m], a_old[m])[0, 1],
             "effet_excl_nouveau": a_new[m & ex].mean() - a_new[m & ~ex].mean() if (m & ex).any() else np.nan,
             "effet_excl_ancien": a_old[m & ex].mean() - a_old[m & ~ex].mean() if (m & ex).any() else np.nan}
        rows.append(r)
        if g in ("EN", "FR") and abs(r["delta_sigma_pct"]) > 25:
            flags.append(f"σ {g} bouge de {r['delta_sigma_pct']:+.1f} %")
        if g in ("EN", "FR", "tout") and r["corr_ancien"] < 0.85:
            flags.append(f"corrélation {g} avec l'ancien arousal = {r['corr_ancien']:.3f} < 0,85")
    T = pd.DataFrame(rows)
    T.to_csv(C.OUT / f"submission_describe_{choice()['tag']}.csv", index=False)
    pd.set_option("display.width", 250)
    print(T.round(4).to_string())
    json.dump({"file": str(dst.relative_to(C.ROOT)), "rows": len(sub), "valence_identical": True, "flags": flags,
               "clipped_arousal_rows": int(((P.arousal < 0) | (P.arousal > 1)).sum()), "choice": choice()},
              open(C.OUT / f"submission_check_{choice()['tag']}.json", "w"), indent=1, ensure_ascii=False)
    C.progress(f"soumission écrite (NON soumise) : {dst.name} ; alertes : {flags or 'aucune'}")


if __name__ == "__main__":
    {"train": cmd_train, "predict": cmd_predict, "write": cmd_write}[sys.argv[1]]()
