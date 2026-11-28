"""RankUp-style semi-supervised regression benchmark on EmoBank.

Uses every numeric feature in emobank_214.parquet. The auxiliary model learns
pairwise order from labelled examples; its rank-derived pseudo targets are
combined with the direct regressor on the unlabeled split. This is a local
benchmark, not evidence of leaderboard performance on parliamentary speeches.
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from scipy.stats import pearsonr, spearmanr

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "Hi-Paris-55/data/emobank_214.parquet"
OUT = ROOT / "artifacts/rankup"
SEED = 42

def scores(y, p):
    return {"MAE": mean_absolute_error(y, p),
            "RMSE": mean_squared_error(y, p) ** .5,
            "R2": r2_score(y, p),
            "Pearson": pearsonr(y, p).statistic,
            "Spearman": spearmanr(y, p).statistic}

def fit_target(frame, target):
    # Preserve all 214 numeric predictors; metadata and target columns excluded.
    excluded = {"id", "split", "clean_text", "valence", "arousal", "dominance", "V", "A", "D"}
    cols = [c for c in frame.select_dtypes(include="number").columns if c not in excluded]
    tr = frame.split.eq("train").to_numpy()
    dv = frame.split.eq("dev").to_numpy()
    te = frame.split.eq("test").to_numpy()
    x = frame[cols].to_numpy(dtype=np.float32)
    y = frame[target].to_numpy(dtype=np.float32)
    # Fit preprocessing on train only.
    prep = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    xt = prep.fit_transform(x[tr]).astype(np.float32)
    xd = prep.transform(x[dv]).astype(np.float32)
    xe = prep.transform(x[te]).astype(np.float32)
    yt, yd, ye = y[tr], y[dv], y[te]

    # Regularized direct regression, alpha selected from dev.
    candidates = []
    for alpha in (1., 10., 100.):
        model = Ridge(alpha=alpha).fit(xt, yt)
        candidates.append((mean_squared_error(yd, model.predict(xd)), alpha, model))
    _, alpha, direct = min(candidates, key=lambda z: z[0])
    pdirect = direct.predict(xe)

    # Pairwise ranking classifier: train only on random labeled pairs to cap
    # memory, then map its pairwise win probability to the empirical target CDF.
    rng = np.random.default_rng(SEED)
    n_pairs = min(250_000, len(yt) * 30)
    ia = rng.integers(0, len(yt), n_pairs)
    ib = rng.integers(0, len(yt), n_pairs)
    keep = np.abs(yt[ia] - yt[ib]) > 1e-5
    ia, ib = ia[keep], ib[keep]
    diff = xt[ia] - xt[ib]
    labels = (yt[ia] > yt[ib]).astype(np.int8)
    ranker = LogisticRegression(C=.1, max_iter=500, random_state=SEED)
    ranker.fit(diff, labels)
    # Score each heldout row against a fixed random reference set, then map
    # average win probability to training target quantiles.
    ref_n = min(1500, len(yt))
    refs = rng.choice(len(yt), ref_n, replace=False)
    def rank_pseudo(xu):
        # Chunking controls pair feature allocation (rows x refs x features).
        win = np.empty(len(xu), dtype=np.float32)
        for start in range(0, len(xu), 64):
            q = xu[start:start+64]
            blocks = (q[:, None, :] - xt[refs][None, :, :]).reshape(-1, xt.shape[1])
            win[start:start+len(q)] = ranker.predict_proba(blocks)[:, 1].reshape(len(q), ref_n).mean(axis=1)
        return np.quantile(yt, np.clip(win, 0, 1))
    pseudo_d = rank_pseudo(xd)
    # RankUp-style regularization: blend direct predictions with rank pseudo
    # labels; choose blend using only dev (here dev also acts as unlabeled pool
    # for the transductive pseudo target, labels only select blend afterward).
    # The pairwise ranker was trained solely on train labels.
    pred_d = direct.predict(xd)
    blends = np.linspace(0, 1, 11)
    blend = min(blends, key=lambda w: mean_squared_error(yd, (1-w)*pred_d+w*pseudo_d))
    # Apply same construction to test, no test labels used in fitting.
    pseudo_e = rank_pseudo(xe)
    rankup = (1-blend)*pdirect + blend*pseudo_e
    # Calibrated target-distribution matching for diagnostic only, no clipping.
    return cols, alpha, blend, {"direct": scores(ye, pdirect), "RankUp": scores(ye, rankup)}, \
        (ye, pdirect, rankup, y[te], target)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    frame = pd.read_parquet(DATA)
    rows, distributions, preds = [], [], {}
    for target in ("valence", "arousal"):
        cols, alpha, blend, metrics, data = fit_target(frame, target)
        for model, values in metrics.items():
            rows.append({"target": target, "model": model, "n_features": len(cols),
                         "ridge_alpha": alpha, "rank_blend": blend, **values})
        truth, direct, rankup, _, _ = data
        for model, values in (("EmoBank_test_truth", truth), ("Ridge_214", direct), ("RankUp_214", rankup)):
            distributions.append({"target": target, "series": model,
                "mean": float(np.mean(values)), "std": float(np.std(values)),
                "q05": float(np.quantile(values,.05)), "q25": float(np.quantile(values,.25)),
                "median": float(np.quantile(values,.5)), "q75": float(np.quantile(values,.75)),
                "q95": float(np.quantile(values,.95)), "min": float(np.min(values)), "max": float(np.max(values))})
        preds[target] = {"truth": truth, "direct": direct, "RankUp": rankup}
    # Distribution comparison on the actual parliamentary test submissions.
    # RankUp here is assessed on EmoBank test because those are the only heldout
    # rows with human labels; do not mix these rows with the challenge domain.
    for name, path in (
        ("TabM_regularized", ROOT / "submission_tabm_214_regularized.csv"),
        ("Ensemble_proxy", ROOT / "artifacts/proxy_experiments/submission_ensemble.csv"),
        ("Adapted_proxy", ROOT / "artifacts/proxy_experiments/submission_adapted.csv"),
    ):
        if path.exists():
            df = pd.read_csv(path)
            cols_map = {"valence": "valence_chunks_weighted_mean", "arousal": "arousal_chunks_weighted_mean"}
            if cols_map["valence"] not in df:
                cols_map = {"valence": "valence", "arousal": "arousal"}
            for target, col in cols_map.items():
                v = df[col].to_numpy()
                distributions.append({"target": target, "series": name,
                    "mean": float(np.mean(v)), "std": float(np.std(v)),
                    "q05": float(np.quantile(v,.05)), "q25": float(np.quantile(v,.25)),
                    "median": float(np.quantile(v,.5)), "q75": float(np.quantile(v,.75)),
                    "q95": float(np.quantile(v,.95)), "min": float(np.min(v)), "max": float(np.max(v))})
    pd.DataFrame(rows).to_csv(OUT / "metrics.csv", index=False)
    pd.DataFrame(distributions).to_csv(OUT / "distributions.csv", index=False)
    print(pd.DataFrame(rows).to_string(index=False))
    print(pd.DataFrame(distributions).to_string(index=False))

if __name__ == "__main__":
    main()
