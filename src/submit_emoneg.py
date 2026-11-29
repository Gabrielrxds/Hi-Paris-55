"""submit_emoneg : soumission combinée (NE PAS soumettre ; l'équipe soumet elle-même).

Valence (toutes les lignes, EN et FR) = TabM 267 variables (214 + EMO 44 + neg2_delta 9), configuration Optuna
trial011 (outputs/optuna_emoneg/best_parameters.json), 15 modèles de plis (5 plis GroupKFold(leakage_group) ×
graines 42 / 17 / 73, comme src/annot2_submit.py), entraînés sur GPU avec le `fit` de src/optuna_emoneg_lib.py.
Variables EMO : EN = professeur GoEmotions (annot2), FR = moyenne des routes A et B (emo_fr, route « AB »).
Variables neg2_delta : src/neg_features.py + src/neg_delta.py, NRC v2.1 pour EN, NRC français pour FR.
Arousal : recopiée à l'identique de outputs/submission_annot2_emo.csv.

    python src/submit_emoneg.py neg       # neg2_delta : contrôle EmoBank (200 phrases), x_test, contrôle de transfert
    python src/submit_emoneg.py train [cfg]   # 15 modèles + OOF + garde-fou HanDeSeT (cfg = trial011 | all214)
    python src/submit_emoneg.py predict   # identités EMO (1 000 lignes EN / FR), valence x_test
    python src/submit_emoneg.py write     # fichier de soumission + asserts + descriptif
Sorties : outputs/submit_emoneg/ uniquement.
"""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "submit_emoneg"
OUT.mkdir(parents=True, exist_ok=True)
A2 = ROOT / "outputs" / "annot_v2"
EF = ROOT / "outputs" / "emo_fr"
CH = ROOT / "Hi!ckathon-Challenge-20261127T194916Z-1-001" / "Hi!ckathon-Challenge"
X_TEST = CH / "x_test_final.csv"
Y_ZERO = CH / "y_test_zero.csv"
EN_SOURCES = ("uk_commons", "us_congress")
FR_SOURCES = ("assemblee", "senat")
LEX_EN = ROOT / "features_minimal/resources/NRC-VAD-v2.1-official.txt"
LEX_FR = ROOT / "data/lexicons/French-NRC-VAD-Lexicon.txt"

FEATURES = json.load(open(ROOT / "features_minimal/feature_names.json"))
FEATURES = list(FEATURES.get("features", FEATURES)) if isinstance(FEATURES, dict) else FEATURES
EMO = json.load(open(A2 / "kept_vars.json", encoding="utf-8"))["kept"]["emo"]
NEGC = [c for c in pd.read_parquet(A2 / "combos" / "eb_neg2_delta.parquet").columns if c != "id"]
COLS = FEATURES + EMO + NEGC
assert len(FEATURES) == 214 and len(EMO) == 44 and len(NEGC) == 9 and len(COLS) == 267
SEEDS = (42, 17, 73)

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def progress(msg):
    p = OUT / "progress.md"
    if not p.exists():
        p.write_text("# submit_emoneg — avancement\n\n", encoding="utf-8")
    with p.open("a", encoding="utf-8") as f:
        f.write(f"- **{datetime.now():%d/%m %H:%M}** — {msg}\n")
    print(msg, flush=True)


def decision(msg):
    p = OUT / "decisions.md"
    if not p.exists():
        p.write_text("# submit_emoneg — décisions\n\n", encoding="utf-8")
    with p.open("a", encoding="utf-8") as f:
        f.write(f"- **{datetime.now():%d/%m %H:%M}** — {msg}\n")


# ---------------------------------------------------------------- variables neg2_delta
_LEX = {}


def lexicons():
    import neg_features as NF
    if not _LEX:
        _LEX["en"], _LEX["fr"] = NF.load_en(LEX_EN), NF.load_fr(LEX_FR)
    return _LEX["en"], _LEX["fr"]


def neg_delta(ids, texts, sources) -> pd.DataFrame:
    """9 variables neg2_delta ; langue « fr » pour assemblee / senat, « en » sinon."""
    import neg_features as NF
    from neg_delta import to_delta
    le, lf = lexicons()
    langs = ["fr" if s in FR_SOURCES else "en" for s in sources]
    F = NF.frame(list(texts), langs, le, lf)
    F.insert(0, "id", np.asarray(ids))
    D = to_delta(F)
    assert list(D.columns) == ["id"] + NEGC
    return D


def read_xtest_text():
    return pd.read_csv(X_TEST, usecols=["id", "clean_text", "source"], dtype={"id": np.int64, "clean_text": str, "source": str})


def cmd_neg():
    from scipy.stats import ks_2samp
    # 1. contrôle EmoBank (200 phrases)
    eb = pd.read_parquet(ROOT / "data/emobank_214.parquet", columns=["id", "clean_text"])
    ref = pd.read_parquet(A2 / "combos" / "eb_neg2_delta.parquet").set_index("id")
    s = eb.sample(200, random_state=20261129)
    d = neg_delta(s.id, s.clean_text.fillna(""), ["emobank"] * len(s)).set_index("id")
    err = float(np.abs(d[NEGC].to_numpy(np.float64) - ref.loc[d.index, NEGC].to_numpy(np.float64)).max())
    progress(f"neg2_delta EmoBank : 200 phrases recalculées, écart max avec eb_neg2_delta.parquet = {err:.2e}")
    assert err < 1e-5, "le code ne redonne pas eb_neg2_delta.parquet"
    # 2. x_test
    t0 = time.time()
    x = read_xtest_text()
    assert len(x) == 372_812 and x.source.isin(EN_SOURCES + FR_SOURCES).all()
    D = neg_delta(x.id, x.clean_text.fillna(""), x.source)
    assert D[NEGC].notna().all().all() and (D.id.to_numpy() == x.id.to_numpy()).all()
    D.insert(1, "source", x.source.to_numpy())
    D.to_parquet(OUT / "xtest_neg2_delta.parquet", index=False)
    progress(f"neg2_delta x_test : {len(D)} lignes ({time.time() - t0:.0f} s) → xtest_neg2_delta.parquet")
    # 3. contrôle de transfert
    ebv = ref[NEGC]
    en = D[D.source.isin(EN_SOURCES)][NEGC]
    fr = D[D.source.isin(FR_SOURCES)][NEGC]
    rows = []
    for c in NEGC:
        r = {"variable": c}
        for k, v in (("EB", ebv[c]), ("EN", en[c]), ("FR", fr[c])):
            r[f"mean_{k}"], r[f"std_{k}"] = float(v.mean()), float(v.std())
        r["KS_EB_EN"] = float(ks_2samp(ebv[c], en[c]).statistic)
        r["KS_EB_FR"] = float(ks_2samp(ebv[c], fr[c]).statistic)
        r["KS_EN_FR"] = float(ks_2samp(en[c], fr[c]).statistic)
        r["alerte_KS_gt_0.5"] = bool(max(r["KS_EB_EN"], r["KS_EB_FR"], r["KS_EN_FR"]) > 0.5)
        rows.append(r)
    T = pd.DataFrame(rows)
    T.to_csv(OUT / "neg2_transfer.csv", index=False)
    pd.set_option("display.width", 250)
    print(T.round(3).to_string())
    progress(f"contrôle de transfert neg2_delta : alertes KS > 0,5 : {T.loc[T['alerte_KS_gt_0.5'], 'variable'].tolist() or 'aucune'}")


# ---------------------------------------------------------------- entraînement
def config_of(name):
    if name == "trial011":
        return json.load(open(ROOT / "outputs/optuna_emoneg/best_parameters.json"))["valence"]["configuration"]
    if name == "all214":
        return json.load(open(ROOT / "tabm_optuna_all214/best_parameters.json"))["valence"]["configuration"]
    raise ValueError(name)


def tone_auc(pred):
    from sklearn.metrics import roc_auc_score
    return float(roc_auc_score(pred[0], pred[1]))


def cmd_train(name="trial011"):
    import torch
    from sklearn.preprocessing import StandardScaler
    import optuna_emoneg_lib as L
    cfg = config_of(name)
    config = L.Configuration(**cfg)
    D = L.load()
    assert D["cols"] == COLS
    x, y, fr = D["x"], D["y"], D["fr"]
    d = OUT / f"models_{name}"
    d.mkdir(exist_ok=True)
    oof, epochs, t0 = np.zeros((3, len(y))), [], time.time()
    for si, seed in enumerate(SEEDS):
        for k, (tr, fi, st, va) in enumerate(D["parts"]):
            # identique à optuna_emoneg_lib.run_fold, en gardant le modèle du pli
            sc = StandardScaler().fit(x[fi]); m, s = y[fi].mean(), y[fi].std()
            X, Y = L._t(sc.transform(x)), L._t((y - m) / s)
            _, ep = L.fit(X[fi], Y[fi], config, seed, (X[st], Y[st]))
            sc = StandardScaler().fit(x[tr]); m, s = y[tr].mean(), y[tr].std()
            X, Y = L._t(sc.transform(x)), L._t((y - m) / s)
            model, _ = L.fit(X[tr], Y[tr], config, seed, epochs=ep)
            oof[si, va] = L.predict(model, X[va]).cpu().numpy() * s + m
            epochs.append(ep)
            torch.save({"state_dict": {kk: v.detach().cpu() for kk, v in model.state_dict().items()}, "features": COLS,
                        "input_mean": sc.mean_.tolist(), "input_scale": sc.scale_.tolist(), "target_mean": float(m),
                        "target_scale": float(s), "configuration": cfg, "seed": seed, "epochs": ep, "target": "valence",
                        "fold": k}, d / f"fold_{k}_seed_{seed}.pt")
            print(f"{name} seed {seed} fold {k} epochs {ep} ({time.time() - t0:.0f} s)", flush=True)
    p = oof.mean(0)
    pd.DataFrame({"id": fr.id, "actual": y, "pred": p}).to_parquet(OUT / f"oof_{name}.parquet", index=False)
    # garde-fou HanDeSeT, protocole § 7.19 : réentraînement sur les 8 062 phrases (époques = médiane CV), 3 graines
    E = int(np.median(epochs))
    sc = StandardScaler().fit(x); m, s = y.mean(), y.std()
    X, Y, XH = L._t(sc.transform(x)), L._t((y - m) / s), L._t(sc.transform(D["xh"]))
    ph = np.mean([L.predict(L.fit(X, Y, config, seed, epochs=E)[0], XH).cpu().numpy() * s + m for seed in SEEDS], 0)
    hd = D["hd"]
    pd.DataFrame({"id": hd.id, "tone": hd.tone, "pred": ph}).to_parquet(OUT / f"handeset_{name}.parquet", index=False)
    # information : AUC de l'ensemble des 15 modèles de plis (celui qui sert à la soumission)
    ms = load_models(d)
    pf = ens(ms, D["xh"])
    ref_oof = pd.read_parquet(ROOT / "outputs/optuna_emoneg" / "oof_trial011.parquet").set_index("id").reindex(fr.id)["pred"].to_numpy() \
        if name == "trial011" else None
    res = {"config_name": name, "configuration": cfg, "epochs_cv": epochs, "n_epochs_at_limit_100": int(sum(e >= 100 for e in epochs)),
           "refit_epochs": E, "OOF_CCC": float(L.ccc(y, p)),
           "OOF_CCC_expected": 0.6486 if name == "trial011" else 0.6421,
           "corr_OOF_vs_optuna_emoneg_trial011": float(np.corrcoef(p, ref_oof)[0, 1]) if ref_oof is not None else None,
           "AUC_HanDeSeT_refit": tone_auc((hd.tone.to_numpy(), ph)),
           "AUC_HanDeSeT_15_fold_models": tone_auc((hd.tone.to_numpy(), pf)),
           "seconds": time.time() - t0}
    res["reproduction_ok"] = bool(abs(res["OOF_CCC"] - 0.6486) <= 0.005) if name == "trial011" else None
    res["guard_ok"] = bool(res["AUC_HanDeSeT_refit"] >= 0.612)
    json.dump(res, open(OUT / f"train_{name}.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "configuration"}, indent=1))
    progress(f"entraînement {name} : CCC OOF {res['OOF_CCC']:.4f} (attendu ≈ 0,6486), AUC HanDeSeT (réentraînement) "
             f"{res['AUC_HanDeSeT_refit']:.4f} (seuil 0,612), AUC 15 modèles de plis {res['AUC_HanDeSeT_15_fold_models']:.4f}, "
             f"{res['n_epochs_at_limit_100']} plis à 100 époques, {res['seconds']:.0f} s")


def load_models(d=None):
    import torch
    import optuna_emoneg_lib as L
    d = d or OUT / f"models_{chosen()}"
    ms = []
    for p in sorted(Path(d).glob("fold_*_seed_*.pt")):
        ck = torch.load(p, weights_only=True, map_location="cpu")
        assert ck["features"] == COLS
        m = L.create_model(len(COLS), L.Configuration(**ck["configuration"]), ck["seed"])
        m.load_state_dict(ck["state_dict"]); m.eval()
        ms.append((m, ck))
    assert len(ms) == 15, len(ms)
    return ms


def ens(ms, x, bs=8192):
    """Moyenne des 15 × 8 têtes, sur CPU (même calcul pour la soumission et l'inférence en direct)."""
    import torch
    torch.set_num_threads(4)
    out = []
    for m, ck in ms:
        z = torch.tensor((x - np.asarray(ck["input_mean"])) / np.asarray(ck["input_scale"]), dtype=torch.float32)
        with torch.no_grad():
            h = torch.cat([m(b).squeeze(-1) for b in z.split(bs)]).numpy()
        out.append(h * ck["target_scale"] + ck["target_mean"])
    return np.concatenate(out, axis=1).mean(1)


def chosen():
    p = OUT / "choice.json"
    return json.load(open(p))["config"] if p.exists() else "trial011"


# ---------------------------------------------------------------- prédiction x_test
def emo_en(texts) -> pd.DataFrame:
    import annot2_features as AF
    AF.ONLY = {"emo"}
    f = AF.block_features(list(texts))
    assert list(f.columns) == EMO and f.notna().all().all()
    return f


def emo_fr(xfr: pd.DataFrame) -> pd.DataFrame:
    """(A+B)/2, même code que emo_fr (src/emofr_submit.fr_emo, route « AB »)."""
    from emofr_submit import fr_emo, route
    assert route() == "AB"
    f = fr_emo(xfr.reset_index(drop=True), "AB")
    assert list(f.columns) == EMO and f.notna().all().all()
    return f


def cmd_predict():
    t0 = time.time()
    rng = np.random.default_rng(20261129)
    chk = {}
    # EN : 214 variables depuis x_test, EMO depuis la soumission EMO
    xen = []
    for ch in pd.read_csv(X_TEST, usecols=["id", "clean_text", "source"] + FEATURES, chunksize=50_000,
                          dtype={c: np.float64 for c in FEATURES} | {"id": np.int64, "clean_text": str, "source": str}):
        xen.append(ch[ch.source.isin(EN_SOURCES)])
    xen = pd.concat(xen, ignore_index=True)
    em_en = pd.read_parquet(A2 / "submit" / "xtest_en_emo.parquet").set_index("id").reindex(xen.id)
    assert em_en.notna().all().all() and len(xen) == 186_406
    i = rng.choice(len(xen), 1000, replace=False)
    re_en = emo_en(xen.clean_text.iloc[i].fillna(""))
    chk["EMO_EN_max_abs_diff_1000"] = float(np.abs(re_en.to_numpy() - em_en[EMO].iloc[i].to_numpy()).max())
    print(f"identité EMO EN (1 000 lignes) : {chk['EMO_EN_max_abs_diff_1000']:.2e} ({time.time() - t0:.0f} s)", flush=True)
    # FR : 214 variables + EMO (A+B)/2 depuis emo_fr
    xfr = pd.read_parquet(EF / "data" / "xte_fr.parquet")
    em_fr = pd.read_parquet(EF / "data" / "xte_fr_emo_AB.parquet")
    assert (em_fr.id.to_numpy() == xfr.id.to_numpy()).all() and len(xfr) == 186_406
    j = rng.choice(len(xfr), 1000, replace=False)
    re_fr = emo_fr(xfr.iloc[j])
    chk["EMO_FR_max_abs_diff_1000"] = float(np.abs(re_fr.to_numpy() - em_fr[EMO].iloc[j].to_numpy()).max())
    print(f"identité EMO FR (1 000 lignes) : {chk['EMO_FR_max_abs_diff_1000']:.2e} ({time.time() - t0:.0f} s)", flush=True)
    assert chk["EMO_EN_max_abs_diff_1000"] < 1e-5 and chk["EMO_FR_max_abs_diff_1000"] < 1e-5, chk
    neg = pd.read_parquet(OUT / "xtest_neg2_delta.parquet").set_index("id")
    ms = load_models()
    parts = []
    for xx, em in ((xen, em_en.reset_index(drop=True)), (xfr, em_fr.drop(columns="id"))):
        full = pd.concat([xx[["id", "source"] + FEATURES].reset_index(drop=True), em[EMO].reset_index(drop=True),
                          neg.reindex(xx.id)[NEGC].reset_index(drop=True)], axis=1)
        assert full[COLS].notna().all().all()
        parts.append(pd.DataFrame({"id": full.id, "source": full.source, "valence": ens(ms, full[COLS].to_numpy(np.float64))}))
    P = pd.concat(parts, ignore_index=True)
    P.to_parquet(OUT / "xtest_valence.parquet", index=False)
    chk["config"] = chosen()
    chk["seconds"] = time.time() - t0
    json.dump(chk, open(OUT / "predict_check.json", "w"), indent=1)
    progress(f"valence x_test prédite ({len(P)} lignes, modèle {chk['config']}) ; identités EMO EN {chk['EMO_EN_max_abs_diff_1000']:.1e}, "
             f"FR {chk['EMO_FR_max_abs_diff_1000']:.1e} ({chk['seconds']:.0f} s)")


# ---------------------------------------------------------------- fichier de soumission
def cmd_write():
    tmpl = pd.read_csv(Y_ZERO)
    a = pd.read_csv(ROOT / "outputs" / "submission_annot2_emo.csv")
    b = pd.read_csv(EF / "submission_emo_fr.csv")
    src = pd.read_parquet(ROOT / "outputs" / "teacher_optuna_test.parquet", columns=["id", "source"])
    P = pd.read_parquet(OUT / "xtest_valence.parquet").set_index("id").reindex(tmpl.id)
    assert len(tmpl) == len(a) == len(b) == len(src) == 372_812 and P.valence.notna().all()
    for z in (a, b, src):
        assert (z.id.astype(np.int64).to_numpy() == tmpl.id.to_numpy()).all()
    assert (P.source.to_numpy() == src.source.to_numpy()).all()
    sub = pd.DataFrame({"id": tmpl.id, "valence_chunks_weighted_mean": np.clip(P.valence.to_numpy(), 0, 1),
                        "arousal_chunks_weighted_mean": a.arousal_chunks_weighted_mean.to_numpy()})
    # asserts (règle de l'équipe)
    assert list(sub.columns) == list(tmpl.columns) and len(sub) == 372_812
    assert (sub.id.to_numpy() == tmpl.id.to_numpy()).all() and sub.notna().all().all()
    assert sub.iloc[:, 1:].ge(0).all().all() and sub.iloc[:, 1:].le(1).all().all()
    assert np.array_equal(sub.arousal_chunks_weighted_mean.to_numpy(), a.arousal_chunks_weighted_mean.to_numpy())
    dst = OUT / "submission_emoneg_fr.csv"
    assert not dst.exists(), f"{dst} existe déjà : ne pas écraser"
    sub.to_csv(dst, index=False)
    back = pd.read_csv(dst)
    assert np.array_equal(back.arousal_chunks_weighted_mean.to_numpy(), a.arousal_chunks_weighted_mean.to_numpy())
    assert np.allclose(back.valence_chunks_weighted_mean.to_numpy(), sub.valence_chunks_weighted_mean.to_numpy(), atol=1e-15)
    v = sub.valence_chunks_weighted_mean.to_numpy()
    groups = {"EN": src.source.isin(EN_SOURCES).to_numpy(), "FR": src.source.isin(FR_SOURCES).to_numpy(),
              **{s: (src.source == s).to_numpy() for s in EN_SOURCES + FR_SOURCES}, "tout": np.ones(len(v), bool)}
    rows, flags = [], []
    for g, msk in groups.items():
        va, vb = a.valence_chunks_weighted_mean.to_numpy()[msk], b.valence_chunks_weighted_mean.to_numpy()[msk]
        r = {"groupe": g, "n": int(msk.sum()), "mean_new": v[msk].mean(), "std_new": v[msk].std(),
             "mean_a_0.59": va.mean(), "std_a_0.59": va.std(), "std_change_vs_a_pct": 100 * (v[msk].std() / va.std() - 1),
             "corr_vs_a_0.59": np.corrcoef(v[msk], va)[0, 1],
             "mean_b_emo_fr": vb.mean(), "std_b_emo_fr": vb.std(), "std_change_vs_b_pct": 100 * (v[msk].std() / vb.std() - 1),
             "corr_vs_b_emo_fr": np.corrcoef(v[msk], vb)[0, 1]}
        rows.append(r)
        if g in ("EN", "FR") and (abs(r["std_change_vs_a_pct"]) > 25 or abs(r["std_change_vs_b_pct"]) > 25):
            flags.append(f"σ {g} bouge de plus de 25 %")
        if r["corr_vs_a_0.59"] < 0.85:
            flags.append(f"corrélation {g} avec la 0,59 < 0,85")
    T = pd.DataFrame(rows)
    T.to_csv(OUT / "submission_describe.csv", index=False)
    pd.set_option("display.width", 250)
    print(T.round(4).to_string())
    json.dump({"file": str(dst.relative_to(ROOT)), "rows": len(sub), "arousal_identical": True, "flags": flags,
               "clipped_valence_rows": int(((P.valence < 0) | (P.valence > 1)).sum())},
              open(OUT / "submission_check.json", "w"), indent=1)
    progress(f"soumission écrite (NON soumise) : {dst.name} ; alertes : {flags or 'aucune'}")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "neg":
        cmd_neg()
    elif c == "train":
        cmd_train(sys.argv[2] if len(sys.argv) > 2 else "trial011")
    elif c == "predict":
        cmd_predict()
    elif c == "write":
        cmd_write()
