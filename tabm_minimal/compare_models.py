"""Compare TabM and RankUp predictions on shared labeled rows and submissions.

For accuracy metrics, inputs must contain actual labels (the OOF files created
by the training commands do). Challenge submissions without labels are compared
only for agreement and output-distribution differences.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

TARGETS = ("valence", "arousal")
SUBMISSION_COLUMNS = {
    "valence": "valence_chunks_weighted_mean",
    "arousal": "arousal_chunks_weighted_mean",
}


def metrics(y: np.ndarray, p: np.ndarray) -> dict[str, float]:
    yc, pc = y - y.mean(), p - p.mean()
    denominator = np.mean(yc**2) + np.mean(pc**2) + (y.mean() - p.mean()) ** 2
    return {
        "CCC": float(2 * np.mean(yc * pc) / denominator) if denominator else 1.0,
        "MAE": float(np.mean(np.abs(y - p))),
        "RMSE": float(np.sqrt(np.mean((y - p) ** 2))),
        "Spearman": float(spearmanr(y, p).statistic) if np.std(y) and np.std(p) else float("nan"),
    }


def read_oof(path: Path, model_name: str) -> pd.DataFrame:
    frame = pd.read_csv(path)
    required = {"id", "target", "actual", "prediction"}
    if not required.issubset(frame.columns):
        raise ValueError(f"{path} must contain columns {sorted(required)}")
    frame = frame[["id", "target", "actual", "prediction"]]
    # Repeated ID/target rows are expected when there are multiple seeds.
    if frame["id"].isna().any():
        raise ValueError(f"Missing IDs in {path}")
    if not set(frame.target).issubset(TARGETS):
        raise ValueError(f"Unexpected target names in {path}")
    if not np.isfinite(frame[["actual", "prediction"]].to_numpy()).all():
        raise ValueError(f"Nonfinite labels or predictions in {path}")
    # Average seed-level predictions first, as TabM's OOF export does.
    labels = frame.groupby(["id", "target"], as_index=False).actual.agg(["min", "max"]).reset_index()
    if (labels["max"] - labels["min"]).abs().max() > 1e-6:
        raise ValueError(f"Conflicting actual labels across repeated rows in {path}")
    collapsed = frame.groupby(["id", "target"], as_index=False).agg(
        actual=("actual", "first"), prediction=("prediction", "mean"))
    collapsed["model"] = model_name
    return collapsed


def compare_oof(tabm_path: Path, rankup_path: Path,
                baseline_name: str = "TabM", candidate_name: str = "RankUp") -> pd.DataFrame:
    tabm, rankup = read_oof(tabm_path, baseline_name), read_oof(rankup_path, candidate_name)
    key = ["id", "target"]
    if set(map(tuple, tabm[key].to_numpy())) != set(map(tuple, rankup[key].to_numpy())):
        raise ValueError("TabM and RankUp OOF rows do not have identical ID/target coverage.")
    joined = tabm.merge(rankup, on=key, suffixes=("_tabm", "_rankup"), validate="one_to_one")
    if not np.allclose(joined.actual_tabm, joined.actual_rankup, atol=1e-6, rtol=0):
        raise ValueError("TabM and RankUp OOF labels differ for shared IDs.")
    rows = []
    for target in TARGETS:
        part = joined[joined.target == target]
        if part.empty:
            continue
        for name, col in ((baseline_name, "prediction_tabm"), (candidate_name, "prediction_rankup")):
            rows.append({"target": target, "model": name, "n": len(part), **metrics(part.actual_tabm.to_numpy(), part[col].to_numpy())})
        rows.append({"target": target, "model": f"{candidate_name}_minus_{baseline_name}", "n": len(part),
                     "CCC": np.nan, "MAE": float(np.mean(np.abs(part.prediction_rankup-part.prediction_tabm))),
                     "RMSE": float(np.sqrt(np.mean((part.prediction_rankup-part.prediction_tabm)**2))),
                     "Spearman": float(spearmanr(part.prediction_tabm, part.prediction_rankup).statistic)})
    return pd.DataFrame(rows)


def compare_submissions(tabm_path: Path, rankup_path: Path,
                        baseline_name: str = "TabM", candidate_name: str = "RankUp") -> tuple[pd.DataFrame, pd.DataFrame]:
    tabm, rankup = pd.read_csv(tabm_path), pd.read_csv(rankup_path)
    for name, frame in (("TabM", tabm), ("RankUp", rankup)):
        if "id" not in frame or frame.id.isna().any() or frame.id.duplicated().any():
            raise ValueError(f"{name} submission requires unique, nonmissing IDs")
    tabm = tabm.rename(columns={SUBMISSION_COLUMNS[t]: t+"_baseline" for t in TARGETS})
    rankup = rankup.rename(columns={SUBMISSION_COLUMNS[t]: t+"_candidate" for t in TARGETS})
    joined = tabm.merge(rankup, on="id", validate="one_to_one")
    if len(joined) != len(tabm) or len(joined) != len(rankup):
        raise ValueError("TabM and RankUp submission IDs differ.")
    agreement, distribution = [], []
    for target in TARGETS:
        left, right = joined[target+"_baseline"].to_numpy(), joined[target+"_candidate"].to_numpy()
        if not np.isfinite(left).all() or not np.isfinite(right).all():
            raise ValueError("Submissions contain nonfinite predictions.")
        # These metrics describe agreement between predictions, not accuracy.
        agreement.append({"target": target, "n": len(joined), **metrics(left, right)})
        for model, values in ((baseline_name, left), (candidate_name, right)):
            distribution.append({"target": target, "model": model, "n": len(values),
                "mean": float(values.mean()), "std": float(values.std()),
                "q05": float(np.quantile(values,.05)), "q25": float(np.quantile(values,.25)),
                "median": float(np.quantile(values,.5)), "q75": float(np.quantile(values,.75)),
                "q95": float(np.quantile(values,.95)), "min": float(values.min()), "max": float(values.max())})
    return pd.DataFrame(agreement), pd.DataFrame(distribution)


def main() -> None:
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tabm-oof", type=Path, default=base/"models/oof_predictions.csv")
    parser.add_argument("--rankup-oof", type=Path, default=base/"models_rankup/oof_predictions.csv")
    parser.add_argument("--tabm-submission", type=Path, default=base/"tabm_predictions.csv")
    parser.add_argument("--rankup-submission", type=Path, default=base/"predictions_rankup.csv")
    parser.add_argument("--baseline-name", default="TabM")
    parser.add_argument("--candidate-name", default="RankUp")
    parser.add_argument("--output", type=Path, default=base/"comparison")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    oof = compare_oof(args.tabm_oof, args.rankup_oof, args.baseline_name, args.candidate_name)
    oof.to_csv(args.output/"oof_metrics.csv", index=False)
    print("OOF scores contre les labels EmoBank (prédictions moyennées sur les graines):")
    print(oof.to_string(index=False))
    if args.tabm_submission.exists() and args.rankup_submission.exists():
        agreement, dist = compare_submissions(args.tabm_submission, args.rankup_submission,
                                               args.baseline_name, args.candidate_name)
        agreement.to_csv(args.output/"submission_agreement.csv", index=False)
        dist.to_csv(args.output/"submission_distributions.csv", index=False)
        print("\nAccord entre soumissions parlementaires (pas une mesure d'exactitude):")
        print(agreement.to_string(index=False))
        print("\nDistributions des soumissions:")
        print(dist.to_string(index=False))


if __name__ == "__main__":
    main()
