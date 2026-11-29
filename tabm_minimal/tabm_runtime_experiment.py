"""Time a fresh seed-42 TabM run on the exact folds used by the experiments."""
from __future__ import annotations
import json,time,argparse
from pathlib import Path
import numpy as np,pandas as pd,pyarrow.parquet as pq,torch
from sklearn.preprocessing import StandardScaler
from model import TARGETS,folds,digest,write_json
from tabm_model import Configuration,fit

def main()->None:
    base=Path(__file__).resolve().parent;p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data',type=Path,default=base/'emobank_train.parquet');p.add_argument('--output',type=Path,default=base/'experiments/tabm_reference_seed42')
    p.add_argument('--seed',type=int,default=42);p.add_argument('--threads',type=int,default=4);a=p.parse_args()
    torch.set_num_threads(a.threads);torch.use_deterministic_algorithms(True)
    meta=pq.read_metadata(a.data).metadata or {};names=json.loads(meta[b'feature_names']);df=pd.read_parquet(a.data)
    x=df[names].to_numpy(dtype=np.float64);cfg=Configuration();rows=[]
    for target in TARGETS:
        y=df[target].to_numpy(dtype=np.float64)
        for fold,(outer,fit_idx,stop_idx,valid) in enumerate(folds(df)):
            start=time.perf_counter();sc=StandardScaler().fit(x[fit_idx]);sx=torch.tensor(sc.transform(x),dtype=torch.float32)
            mean=float(y[fit_idx].mean());scale=max(float(y[fit_idx].std()),1e-8);sy=torch.tensor((y-mean)/scale,dtype=torch.float32)
            _,epochs,_=fit(sx[fit_idx],sy[fit_idx],cfg,a.seed,(sx[stop_idx],sy[stop_idx]));inner_time=time.perf_counter()-start
            start=time.perf_counter();sc=StandardScaler().fit(x[outer]);sx=torch.tensor(sc.transform(x),dtype=torch.float32)
            mean=float(y[outer].mean());scale=max(float(y[outer].std()),1e-8);sy=torch.tensor((y-mean)/scale,dtype=torch.float32)
            _,_,_=fit(sx[outer],sy[outer],cfg,a.seed,epochs=epochs);refit_time=time.perf_counter()-start
            rows.append({'target':target,'fold':fold,'seed':a.seed,'inner_fit_seconds':inner_time,'refit_seconds':refit_time,
                         'total_seconds':inner_time+refit_time,'selected_epochs':epochs})
            print(f"TabM {target} fold={fold} inner={inner_time:.1f}s refit={refit_time:.1f}s",flush=True)
    a.output.mkdir(parents=True,exist_ok=True);pd.DataFrame(rows).to_csv(a.output/'training_times.csv',index=False)
    write_json(a.output/'manifest.json',{'seed':a.seed,'config':cfg.__dict__,'data_sha256':digest(a.data),'folds':5,'rows':len(df)})
    print(f"Total TabM fit wall time: {sum(r['total_seconds'] for r in rows):.1f}s")

if __name__=='__main__':main()
