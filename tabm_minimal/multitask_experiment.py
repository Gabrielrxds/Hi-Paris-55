"""Shared-backbone TabM with equally weighted valence/arousal regression losses."""
from __future__ import annotations

import argparse
import copy
import json
from dataclasses import asdict
from pathlib import Path
import time
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import torch
from sklearn.preprocessing import StandardScaler
from torch import Tensor, nn
from tabm import TabM

from model import TARGETS, digest, folds, scores, write_json
from tabm_model import Configuration, ccc_loss, objective


class MultiTaskTabM(nn.Module):
    """One TabM ensemble backbone with both target heads on each member."""
    def __init__(self,n_features:int,config:Configuration,seed:int):
        super().__init__(); torch.manual_seed(seed); np.random.seed(seed); self.k=config.members
        self.backbone=TabM.make(n_num_features=n_features,d_out=None,n_blocks=config.blocks,
            d_block=config.width,k=config.members,dropout=config.dropout)
        self.weight=nn.Parameter(torch.empty(config.members,config.width,2)); self.bias=nn.Parameter(torch.zeros(config.members,2))
        nn.init.xavier_uniform_(self.weight)
    def forward(self,x:Tensor)->Tensor:
        h=self.backbone(x)
        return torch.einsum("bkd,kdt->bkt",h,self.weight)+self.bias


def predict(model:nn.Module,x:Tensor,batch_size:int=4096)->Tensor:
    model.eval()
    with torch.no_grad(): return torch.cat([model(b).mean(dim=1) for b in x.split(batch_size)])


def multitask_loss(pred:Tensor,y:Tensor,mse_weight:float)->Tensor:
    return .5*objective(pred[:,:,0],y[:,0],mse_weight)+.5*objective(pred[:,:,1],y[:,1],mse_weight)


def fit(x:Tensor,y:Tensor,cfg:Configuration,seed:int,stopping:tuple[Tensor,Tensor]|None=None,
        epochs:int|None=None)->tuple[MultiTaskTabM,int]:
    model=MultiTaskTabM(x.shape[1],cfg,seed); opt=torch.optim.AdamW(model.parameters(),lr=cfg.learning_rate,weight_decay=cfg.weight_decay)
    best,best_epoch,best_state=float("inf"),0,None
    for epoch in range(1,(epochs or cfg.epochs)+1):
        model.train(); order=torch.randperm(len(x)); batches=order.tensor_split(max(1,len(x)//cfg.batch_size))
        for ids in batches:
            loss=multitask_loss(model(x[ids]),y[ids],cfg.mse_weight)
            opt.zero_grad(set_to_none=True); loss.backward(); nn.utils.clip_grad_norm_(model.parameters(),5.); opt.step()
        if stopping is not None:
            model.eval()
            with torch.no_grad(): p=predict(model,stopping[0]); val_loss=float(.5*ccc_loss(p[:,0,None],stopping[1][:,0])+.5*ccc_loss(p[:,1,None],stopping[1][:,1]))
            if val_loss<best-1e-6: best,best_epoch,best_state=val_loss,epoch,copy.deepcopy(model.state_dict())
            if epoch-best_epoch>=cfg.patience: break
        else: best_epoch=epoch
    if best_state is not None:model.load_state_dict(best_state)
    return model,best_epoch or (epochs or cfg.epochs)


def train(args:argparse.Namespace)->None:
    torch.set_num_threads(args.threads);torch.use_deterministic_algorithms(True)
    meta=pq.read_metadata(args.data).metadata or {};names=json.loads(meta[b"feature_names"]);frame=pd.read_parquet(args.data)
    x=frame[names].to_numpy(dtype=np.float64); y=frame[list(TARGETS)].to_numpy(dtype=np.float64);cfg=Configuration(epochs=args.epochs)
    manifest={"features":names,"targets":list(TARGETS),"seed":args.seed,"config":asdict(cfg),"folds":5,"data_sha256":digest(args.data),"task_weights":[.5,.5]}
    args.output.mkdir(parents=True,exist_ok=True);mp=args.output/"manifest.json"
    if mp.exists() and json.loads(mp.read_text(encoding="utf-8"))!=manifest:raise ValueError("Output directory has another experiment.")
    write_json(mp,manifest); folds_data=folds(frame); oof=[];times=[]; records=[]
    for fold,(outer,fit_idx,stop_idx,valid) in enumerate(folds_data):
        start=time.perf_counter(); inner_scaler=StandardScaler().fit(x[fit_idx]); inner_x=torch.tensor(inner_scaler.transform(x),dtype=torch.float32)
        im=y[fit_idx].mean(axis=0); isc=np.maximum(y[fit_idx].std(axis=0),1e-8); inner_y=torch.tensor((y-im)/isc,dtype=torch.float32)
        _,duration=fit(inner_x[fit_idx],inner_y[fit_idx],cfg,args.seed,(inner_x[stop_idx],inner_y[stop_idx]))
        scaler=StandardScaler().fit(x[outer]);sx=torch.tensor(scaler.transform(x),dtype=torch.float32)
        mean=y[outer].mean(axis=0);scale=np.maximum(y[outer].std(axis=0),1e-8);sy=torch.tensor((y-mean)/scale,dtype=torch.float32)
        model,_=fit(sx[outer],sy[outer],cfg,args.seed,epochs=duration);pred=predict(model,sx[valid]).numpy()*scale+mean
        path=args.output/f"fold{fold}_seed{args.seed}.pt";saved={"state_dict":model.state_dict(),"features":names,"fold":fold,"seed":args.seed,
            "config":asdict(cfg),"input_mean":scaler.mean_.tolist(),"input_scale":scaler.scale_.tolist(),
            "target_mean":mean.tolist(),"target_scale":scale.tolist(),"epochs":duration,"validation_prediction":pred.tolist()}
        torch.save(saved,path);records.append({"path":path.name,"sha256":digest(path),"fold":fold,"seed":args.seed})
        part=frame.iloc[valid][["id"]].copy();part["fold"]=fold
        for j,t in enumerate(TARGETS):part[f"actual_{t}"]=y[valid,j];part[f"prediction_{t}"]=pred[:,j]
        oof.append(part);times.append({"fold":fold,"seed":args.seed,"fit_seconds":time.perf_counter()-start,"selected_epochs":duration})
        print(f"MultiTask fold={fold} epochs={duration}",flush=True)
    data=pd.concat(oof,ignore_index=True);data.to_csv(args.output/"oof_predictions.csv",index=False)
    summary=pd.DataFrame([{"target":t,**scores(data[f"actual_{t}"].to_numpy(),data[f"prediction_{t}"].to_numpy())} for t in TARGETS])
    summary.to_csv(args.output/"validation_metrics.csv",index=False);pd.DataFrame(times).to_csv(args.output/"training_times.csv",index=False);write_json(args.output/"models.json",records)
    print(summary.to_string(index=False))


def infer(args:argparse.Namespace)->None:
    torch.set_num_threads(args.threads);manifest=json.loads((args.models/"manifest.json").read_text(encoding="utf-8"));names=manifest["features"];cfg=Configuration(**manifest["config"]);models=[]
    for rec in json.loads((args.models/"models.json").read_text(encoding="utf-8")):
        path=args.models/rec["path"]
        if digest(path)!=rec["sha256"]:raise ValueError("Checkpoint checksum mismatch")
        state=torch.load(path,map_location="cpu",weights_only=True);model=MultiTaskTabM(len(names),cfg,state["seed"]);model.load_state_dict(state["state_dict"]);model.eval();models.append((model,state))
    outputs=[]
    for chunk in pd.read_csv(args.input,usecols=["id",*names],chunksize=20000):
        raw=chunk[names].to_numpy(dtype=np.float64);out=chunk[["id"]].copy();total=np.zeros((len(chunk),2))
        for model,state in models:
            z=torch.tensor((raw-np.asarray(state["input_mean"]))/np.asarray(state["input_scale"]),dtype=torch.float32)
            total+=(predict(model,z).numpy()*np.asarray(state["target_scale"])+np.asarray(state["target_mean"]))/len(models)
        out["valence_chunks_weighted_mean"]=total[:,0];out["arousal_chunks_weighted_mean"]=total[:,1];outputs.append(out)
        print(f"Predicted {sum(map(len,outputs))} rows",flush=True)
    result=pd.concat(outputs,ignore_index=True)
    if args.template:
        template=pd.read_csv(args.template,usecols=["id"])
        if template.id.duplicated().any() or set(template.id)!=set(result.id):raise ValueError("Template IDs differ.")
        result=result.set_index("id").loc[template.id].reset_index()
    args.output.parent.mkdir(parents=True,exist_ok=True);result.to_csv(args.output,index=False,float_format="%.12g")


def main()->None:
    base=Path(__file__).resolve().parent;p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="command",required=True)
    tr=s.add_parser("train");tr.add_argument("--data",type=Path,default=base/"emobank_train.parquet");tr.add_argument("--output",type=Path,default=base/"experiments/multitask_tabm");tr.add_argument("--seed",type=int,default=42);tr.add_argument("--epochs",type=int,default=100);tr.add_argument("--threads",type=int,default=4)
    pr=s.add_parser("predict");pr.add_argument("--models",type=Path,default=base/"experiments/multitask_tabm");pr.add_argument("--input",type=Path,default=base/"x_test_final.csv");pr.add_argument("--template",type=Path,default=base/"y_test_zero.csv");pr.add_argument("--output",type=Path,default=base/"predictions_multitask_tabm.csv");pr.add_argument("--threads",type=int,default=4)
    a=p.parse_args();train(a) if a.command=="train" else infer(a)


if __name__=="__main__":main()
