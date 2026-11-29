"""Compare a one-seed experiment against same-seed independent TabM OOF."""
from __future__ import annotations

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr
from compare_models import metrics

BASE=Path(__file__).resolve().parent

def main()->None:
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--candidate",type=Path,required=True)
    p.add_argument("--kind",choices=("long","multitask"),default="long");p.add_argument("--seed",type=int,default=42)
    p.add_argument("--name",default="candidate");p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    baseline=pd.read_csv(BASE/"models/oof_by_seed.csv");baseline=baseline[baseline.seed==a.seed]
    base=baseline.groupby(["id","target"],as_index=False).agg(actual=("actual","first"),prediction=("prediction","mean"))
    cand=pd.read_csv(a.candidate)
    if a.kind=="multitask":
        cand=pd.concat([cand[["id",f"actual_{t}",f"prediction_{t}"]].rename(columns={f"actual_{t}":"actual",f"prediction_{t}":"prediction"}).assign(target=t) for t in ("valence","arousal")],ignore_index=True)
    cand=cand[["id","target","actual","prediction"]].groupby(["id","target"],as_index=False).agg(actual=("actual","first"),prediction=("prediction","mean"))
    keys=["id","target"]
    if set(map(tuple,base[keys].to_numpy()))!=set(map(tuple,cand[keys].to_numpy())):raise ValueError("OOF ID/target coverage differs from baseline.")
    joined=base.merge(cand,on=keys,suffixes=("_tabm","_candidate"),validate="one_to_one")
    if not np.allclose(joined.actual_tabm,joined.actual_candidate,atol=1e-6,rtol=0):raise ValueError("OOF ground truth differs.")
    rows=[]
    for target,g in joined.groupby("target"):
        y=g.actual_tabm.to_numpy()
        for model,col in ((f"TabM_seed{a.seed}","prediction_tabm"),(a.name,"prediction_candidate")):
            pred=g[col].to_numpy();rows.append({"target":target,"model":model,"n":len(g),**metrics(y,pred),
                "Pearson":float(pearsonr(y,pred).statistic),"mean_actual":float(y.mean()),"std_actual":float(y.std()),
                "mean_prediction":float(pred.mean()),"std_prediction":float(pred.std())})
    result=pd.DataFrame(rows);a.output.mkdir(parents=True,exist_ok=True);result.to_csv(a.output/"comparison_metrics.csv",index=False)
    print(result.to_string(index=False,float_format=lambda x:f"{x:.6f}"))
    timing=a.candidate.parent/"training_times.csv"
    if timing.exists():
        times=pd.read_csv(timing);print(f"Training wall-time sum over folds/targets: {times.fit_seconds.sum():.1f} sec")

if __name__=="__main__":main()
