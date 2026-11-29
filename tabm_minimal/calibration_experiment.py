"""OOF diagnostics and leakage-safe affine calibration experiment for TabM."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import torch
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler

from model import TARGETS, digest, folds, scores
from tabm_model import Configuration, fit, predict


def diagnostics(y: np.ndarray, p: np.ndarray) -> dict[str, float]:
    r = float(np.corrcoef(y, p)[0, 1])
    sy, sp = float(y.std()), float(p.std())
    factor = 2 * sy * sp / (sy**2 + sp**2 + (float(y.mean())-float(p.mean()))**2)
    ccc = r * factor
    return {"Pearson": r, "CCC": ccc, "concordance_factor": factor,
            "mean_actual": float(y.mean()), "std_actual": sy,
            "mean_prediction": float(p.mean()), "std_prediction": sp}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("emobank_train.parquet"))
    parser.add_argument("--oof", type=Path, default=Path(__file__).parent/"models/oof_predictions.csv")
    parser.add_argument("--output", type=Path, default=Path(__file__).parent/"experiments/calibration")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--threads", type=int, default=4)
    args = parser.parse_args(); args.output.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(args.threads); torch.use_deterministic_algorithms(True)
    # Requested OOF descriptive diagnostics from the existing three-seed TabM.
    existing = pd.read_csv(args.oof)
    diagnostic_rows = []
    for target, part in existing.groupby("target"):
        y, p = part.actual.to_numpy(), part.prediction.to_numpy()
        diagnostic_rows.append({"target": target, "source": "TabM_existing_3seed_OOF", **diagnostics(y,p)})
    pd.DataFrame(diagnostic_rows).to_csv(args.output/"oof_diagnostics.csv", index=False)

    # Independent calibration partition nested inside each outer training fold.
    metadata = pq.read_metadata(args.data).metadata or {}
    names = json.loads(metadata[b"feature_names"]); frame = pd.read_parquet(args.data)
    x = frame[names].to_numpy(dtype=np.float64)
    cfg = Configuration()
    rows, parameters = [], []
    for fold, (outer, _, _, valid) in enumerate(folds(frame)):
        base_rel, cal_rel = next(GroupShuffleSplit(n_splits=1, test_size=.2,
            random_state=20261210 + fold).split(outer, groups=frame.iloc[outer].leakage_group))
        base_idx, cal_idx = outer[base_rel], outer[cal_rel]
        fit_rel, stop_rel = next(GroupShuffleSplit(n_splits=1, test_size=.2,
            random_state=20261128 + fold).split(base_idx, groups=frame.iloc[base_idx].leakage_group))
        fit_idx, stop_idx = base_idx[fit_rel], base_idx[stop_rel]
        # Ensure document/text components do not cross fitting, stopping,
        # calibration, or outer evaluation partitions.
        parts = [fit_idx, stop_idx, cal_idx, valid]
        for i in range(len(parts)):
            for j in range(i+1,len(parts)):
                if set(frame.iloc[parts[i]].leakage_group) & set(frame.iloc[parts[j]].leakage_group):
                    raise ValueError("Leakage group crosses a calibration partition.")
        inner_scaler = StandardScaler().fit(x[fit_idx])
        inner_x = torch.tensor(inner_scaler.transform(x), dtype=torch.float32)
        for target in TARGETS:
            y = frame[target].to_numpy(dtype=np.float64)
            inner_mean, inner_scale = float(y[fit_idx].mean()), max(float(y[fit_idx].std()),1e-8)
            inner_y = torch.tensor((y-inner_mean)/inner_scale,dtype=torch.float32)
            _, duration, _ = fit(inner_x[fit_idx],inner_y[fit_idx],cfg,args.seed,
                                 (inner_x[stop_idx],inner_y[stop_idx]))
            scaler = StandardScaler().fit(x[base_idx])
            mean, scale = float(y[base_idx].mean()), max(float(y[base_idx].std()),1e-8)
            scaled_x = torch.tensor(scaler.transform(x),dtype=torch.float32)
            scaled_y = torch.tensor((y-mean)/scale,dtype=torch.float32)
            model,_,_ = fit(scaled_x[base_idx],scaled_y[base_idx],cfg,args.seed,epochs=duration)
            pred_cal = predict(model,scaled_x[cal_idx]).numpy()*scale+mean
            pred_valid = predict(model,scaled_x[valid]).numpy()*scale+mean
            calibrator = LinearRegression().fit(pred_cal[:,None],y[cal_idx])
            calibrated = calibrator.predict(pred_valid[:,None])
            parameters.append({"target":target,"fold":fold,"seed":args.seed,
                "slope":float(calibrator.coef_[0]),"intercept":float(calibrator.intercept_),
                "n_calibration":len(cal_idx),"base_train_rows":len(base_idx),"selected_epochs":duration})
            for idx, truth, raw, adj in zip(valid,y[valid],pred_valid,calibrated,strict=True):
                rows.append({"id":frame.iloc[idx].id,"target":target,"fold":fold,
                    "actual":truth,"prediction_raw":raw,"prediction_calibrated":adj})
            print(f"calibration {target} fold={fold} slope={calibrator.coef_[0]:.3f} intercept={calibrator.intercept_:.3f}",flush=True)
    pred = pd.DataFrame(rows); pred.to_csv(args.output/"independent_calibration_oof.csv",index=False)
    pd.DataFrame(parameters).to_csv(args.output/"calibration_parameters.csv",index=False)
    result=[]
    for target,part in pred.groupby("target"):
        y=part.actual.to_numpy()
        for label,col in (("before", "prediction_raw"),("after", "prediction_calibrated")):
            p=part[col].to_numpy()
            result.append({"target":target,"calibration":label,**scores(y,p),**diagnostics(y,p)})
    pd.DataFrame(result).to_csv(args.output/"independent_calibration_metrics.csv",index=False)
    print(pd.DataFrame(result).to_string(index=False))


if __name__ == "__main__":
    main()
