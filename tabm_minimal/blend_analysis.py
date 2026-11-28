"""Evaluate and export a weighted TabM / RankUp FixMatch blend."""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from compare_models import metrics

BASE = Path(__file__).resolve().parent
OOF_TABM = BASE / "models/oof_predictions.csv"
OOF_RANKUP = BASE / "models_rankup/oof_predictions.csv"
FOLDS = BASE / "models/oof_by_seed.csv"
SUB_TABM = BASE / "tabm_predictions.csv"
SUB_RANKUP = BASE / "predictions_rankup_fixmatch.csv"
OUT = BASE / "comparison_blend"


def blend_metrics(y: np.ndarray, p: np.ndarray) -> dict[str, float]:
    return metrics(y, p)


def main() -> None:
    tabm = pd.read_csv(OOF_TABM).groupby(["id", "target"], as_index=False).agg(
        actual=("actual", "first"), tabm=("prediction", "mean"))
    rankup = pd.read_csv(OOF_RANKUP).groupby(["id", "target"], as_index=False).agg(
        actual=("actual", "first"), rankup=("prediction", "mean"))
    folds = pd.read_csv(FOLDS).groupby(["id", "target"], as_index=False).fold.first()
    df = tabm.merge(rankup[["id", "target", "actual", "rankup"]],
                    on=["id", "target"], suffixes=("_tabm", "_rankup"), validate="one_to_one")
    df = df.merge(folds, on=["id", "target"], validate="one_to_one")
    if not np.allclose(df.actual_tabm, df.actual_rankup, atol=1e-6, rtol=0):
        raise ValueError("The two OOF files do not contain identical labels.")
    df["actual"] = df.actual_tabm
    weights = np.linspace(0, 1, 101)  # weight on TabM
    result_rows, cv_rows = [], []
    df["cv_prediction"] = np.nan
    for target, part in df.groupby("target"):
        y = part.actual.to_numpy()
        p_t, p_r = part.tabm.to_numpy(), part.rankup.to_numpy()
        for name, pred in (("TabM", p_t), ("RankUp_FixMatch", p_r),
                           ("blend_0.7_TabM_0.3_RankUp", .7*p_t+.3*p_r),
                           ("blend_0.9_TabM_0.1_RankUp", .9*p_t+.1*p_r)):
            result_rows.append({"target": target, "model": name, **blend_metrics(y, pred)})
        cv_pred = np.empty(len(part)); chosen = []
        for fold in sorted(part.fold.unique()):
            train = part.fold.to_numpy() != fold
            valid = ~train
            best_weight = max(weights, key=lambda w: blend_metrics(
                part.actual.to_numpy()[train], w*part.tabm.to_numpy()[train] + (1-w)*part.rankup.to_numpy()[train])["CCC"])
            cv_pred[valid] = best_weight*p_t[valid] + (1-best_weight)*p_r[valid]
            chosen.append({"target": target, "heldout_fold": int(fold), "tabm_weight_selected_on_other_folds": best_weight})
        df.loc[part.index, "cv_prediction"] = cv_pred
        result_rows.append({"target": target, "model": "fold_CV_weight_selected_by_CCC",
                            **blend_metrics(y, cv_pred)})
        cv_rows.extend(chosen)
    OUT.mkdir(exist_ok=True)
    pd.DataFrame(result_rows).to_csv(OUT/"oof_blend_metrics.csv", index=False)
    pd.DataFrame(cv_rows).to_csv(OUT/"oof_cv_weights.csv", index=False)

    a, b = pd.read_csv(SUB_TABM), pd.read_csv(SUB_RANKUP)
    if not a.id.equals(b.id):
        raise ValueError("TabM and RankUp submission IDs/order differ.")
    blended = a[["id"]].copy()
    blended_90 = a[["id"]].copy()
    for target, col in (("valence", "valence_chunks_weighted_mean"),
                        ("arousal", "arousal_chunks_weighted_mean")):
        blended[col] = .7*a[col] + .3*b[col]
        blended_90[col] = .9*a[col] + .1*b[col]
    blended.to_csv(BASE/"predictions_blend_tabm07_rankup03.csv", index=False, float_format="%.12g")
    blended_90.to_csv(BASE/"predictions_blend_tabm09_rankup01.csv", index=False, float_format="%.12g")
    dist_rows = []
    for target, col in (("valence", "valence_chunks_weighted_mean"),
                        ("arousal", "arousal_chunks_weighted_mean")):
        for name, frame in (("TabM", a), ("RankUp_FixMatch", b),
                            ("blend_0.7_TabM_0.3_RankUp", blended),
                            ("blend_0.9_TabM_0.1_RankUp", blended_90)):
            values = frame[col].to_numpy()
            dist_rows.append({"target": target, "model": name, "mean": float(values.mean()),
                "std": float(values.std()), "q05": float(np.quantile(values,.05)),
                "median": float(np.quantile(values,.5)), "q95": float(np.quantile(values,.95)),
                "min": float(values.min()), "max": float(values.max())})
    pd.DataFrame(dist_rows).to_csv(OUT/"submission_distributions.csv", index=False)
    print("OOF comparison (0.7 TabM + 0.3 RankUp FixMatch):")
    print(pd.DataFrame(result_rows).to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print("\nFold-wise CCC-selected TabM weights:")
    print(pd.DataFrame(cv_rows).to_string(index=False))
    print("\nCandidate parliamentary blend written to", BASE/"predictions_blend_tabm07_rankup03.csv")
    print("Candidate parliamentary blend written to", BASE/"predictions_blend_tabm09_rankup01.csv")


if __name__ == "__main__":
    main()
