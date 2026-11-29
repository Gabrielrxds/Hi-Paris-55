"""Fold-isolated TabM experiments with official Piecewise Linear Embeddings."""
from __future__ import annotations

import argparse
import copy
import json
from dataclasses import asdict
from pathlib import Path
import time
import warnings
from typing import Any

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import torch
from rtdl_num_embeddings import PiecewiseLinearEmbeddings, compute_bins
from sklearn.preprocessing import StandardScaler
from torch import Tensor

from model import TARGETS, digest, folds, scores, write_json
from tabm_model import Configuration, objective, predict
from tabm import TabM

warnings.filterwarnings("ignore", message=r"The \d+-th feature has just two bin edges")


def fold_bins(x: np.ndarray, n_bins: int = 16) -> list[Tensor]:
    """Compute quantile bin edges from training rows only, with constants handled."""
    xt = torch.as_tensor(x, dtype=torch.float32)
    active = torch.as_tensor(np.ptp(x, axis=0) > 1e-8)
    bins: list[Tensor | None] = [None] * x.shape[1]
    if active.any():
        computed = compute_bins(xt[:, active], n_bins=n_bins)
        active_indices = torch.nonzero(active, as_tuple=True)[0].tolist()
        for i, edges in zip(active_indices, computed, strict=True):
            bins[i] = edges
    for i in torch.nonzero(~active, as_tuple=True)[0].tolist():
        center = float(xt[0, i]); eps = max(abs(center)*1e-6, 1e-6)
        bins[i] = torch.tensor([center-eps, center+eps], dtype=torch.float32)
    return [x for x in bins if x is not None]


def create_ple(n_features: int, config: Configuration, seed: int,
               bins: list[Tensor], embedding_dim: int) -> TabM:
    torch.manual_seed(seed); np.random.seed(seed)
    emb = PiecewiseLinearEmbeddings(bins, d_embedding=embedding_dim,
                                    activation=False, version="B")
    return TabM.make(n_num_features=n_features, d_out=1, num_embeddings=emb,
        n_blocks=config.blocks, d_block=config.width, k=config.members,
        dropout=config.dropout)


def fit_ple(x: Tensor, y: Tensor, config: Configuration, seed: int,
            bins: list[Tensor], dim: int,
            stopping: tuple[Tensor, Tensor] | None = None,
            epochs: int | None = None) -> tuple[TabM, int]:
    model = create_ple(x.shape[1], config, seed, bins, dim)
    opt = torch.optim.AdamW(model.parameters(), lr=config.learning_rate,
                            weight_decay=config.weight_decay)
    best, best_epoch, best_state = float("inf"), 0, None
    for epoch in range(1, (epochs or config.epochs)+1):
        model.train(); permutation = torch.randperm(len(x))
        batches = permutation.tensor_split(max(1, len(x)//config.batch_size))
        for ids in batches:
            pred = model(x[ids]).squeeze(-1)
            loss = objective(pred, y[ids], config.mse_weight)
            opt.zero_grad(set_to_none=True); loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(),5.0); opt.step()
        if stopping is not None:
            val = float(1 - __import__("tabm_model").ccc_loss(predict(model,stopping[0])[:,None],stopping[1]))
            if 1-val < best-1e-6:
                best, best_epoch = 1-val, epoch
                best_state = copy.deepcopy(model.state_dict())
            if epoch-best_epoch >= config.patience: break
        else:
            best_epoch=epoch
    if best_state is not None: model.load_state_dict(best_state)
    return model,best_epoch or (epochs or config.epochs)


def train(args: argparse.Namespace) -> None:
    torch.set_num_threads(args.threads); torch.use_deterministic_algorithms(True)
    meta=pq.read_metadata(args.data).metadata or {}; names=json.loads(meta[b"feature_names"])
    frame=pd.read_parquet(args.data); x=frame[names].to_numpy(dtype=np.float64)
    cfg=Configuration(epochs=args.epochs)
    manifest={"features":names,"targets":list(TARGETS),"seed":args.seed,
        "config":asdict(cfg),"embedding_dim":args.embedding_dim,"n_bins":args.n_bins,
        "bins_method":"quantile","data_sha256":digest(args.data),"folds":5}
    args.output.mkdir(parents=True,exist_ok=True); mp=args.output/"manifest.json"
    if mp.exists() and json.loads(mp.read_text(encoding="utf-8"))!=manifest:
        raise ValueError("Output directory has a different experiment manifest.")
    write_json(mp,manifest); rows=[]; timings=[]; records=[]
    for fold,(outer,fit_idx,stop_idx,valid) in enumerate(folds(frame)):
        for target in TARGETS:
            start=time.perf_counter(); y=frame[target].to_numpy(dtype=np.float64)
            inner_scaler=StandardScaler().fit(x[fit_idx]); inner_x=inner_scaler.transform(x).astype(np.float32)
            inner_mean=float(y[fit_idx].mean()); inner_scale=max(float(y[fit_idx].std()),1e-8)
            inner_y=((y-inner_mean)/inner_scale).astype(np.float32)
            bins_inner=fold_bins(inner_x[fit_idx],args.n_bins)
            _,duration=fit_ple(torch.tensor(inner_x[fit_idx]),torch.tensor(inner_y[fit_idx]),cfg,args.seed,
                bins_inner,args.embedding_dim,(torch.tensor(inner_x[stop_idx]),torch.tensor(inner_y[stop_idx])))
            scaler=StandardScaler().fit(x[outer]); scaled=scaler.transform(x).astype(np.float32)
            mean=float(y[outer].mean()); scale=max(float(y[outer].std()),1e-8)
            target_scaled=((y-mean)/scale).astype(np.float32)
            bins_outer=fold_bins(scaled[outer],args.n_bins)
            model,_=fit_ple(torch.tensor(scaled[outer]),torch.tensor(target_scaled[outer]),cfg,args.seed,
                            bins_outer,args.embedding_dim,epochs=duration)
            pred=predict(model,torch.tensor(scaled[valid])).numpy()*scale+mean
            path=args.output/f"{target}_fold{fold}_seed{args.seed}.pt"
            saved={"state_dict":model.state_dict(),"features":names,"target":target,"fold":fold,"seed":args.seed,
                "config":asdict(cfg),"embedding_dim":args.embedding_dim,"n_bins":args.n_bins,
                "bins":[b.tolist() for b in bins_outer],"input_mean":scaler.mean_.tolist(),
                "input_scale":scaler.scale_.tolist(),"target_mean":mean,"target_scale":scale,
                "epochs":duration,"validation_prediction":pred.tolist()}
            torch.save(saved,path); records.append({"path":path.name,"sha256":digest(path),"target":target,"fold":fold,"seed":args.seed})
            part=frame.iloc[valid][["id"]].copy(); part["target"]=target; part["fold"]=fold
            part["actual"]=y[valid]; part["prediction"]=pred; rows.append(part)
            timings.append({"target":target,"fold":fold,"seed":args.seed,"fit_seconds":time.perf_counter()-start,"selected_epochs":duration})
            print(f"PLE-d{args.embedding_dim} {target} fold={fold} epochs={duration}",flush=True)
    oof=pd.concat(rows,ignore_index=True); oof.to_csv(args.output/"oof_predictions.csv",index=False)
    summary=pd.DataFrame([{"target":t,**scores(g.actual.to_numpy(),g.prediction.to_numpy())} for t,g in oof.groupby("target")])
    summary.to_csv(args.output/"validation_metrics.csv",index=False); pd.DataFrame(timings).to_csv(args.output/"training_times.csv",index=False)
    write_json(args.output/"models.json",records); print(summary.to_string(index=False))


def infer(args: argparse.Namespace) -> None:
    torch.set_num_threads(args.threads)
    manifest=json.loads((args.models/"manifest.json").read_text(encoding="utf-8")); names=manifest["features"]
    cfg=Configuration(**manifest["config"]); models={t:[] for t in TARGETS}
    for rec in json.loads((args.models/"models.json").read_text(encoding="utf-8")):
        path=args.models/rec["path"]
        if digest(path)!=rec["sha256"]: raise ValueError(f"Checkpoint checksum mismatch: {path.name}")
        state=torch.load(path,map_location="cpu",weights_only=True)
        bins=[torch.tensor(b,dtype=torch.float32) for b in state["bins"]]
        model=create_ple(len(names),cfg,state["seed"],bins,state["embedding_dim"])
        model.load_state_dict(state["state_dict"]); model.eval(); models[state["target"]].append((model,state))
    output=[]
    for chunk in pd.read_csv(args.input,usecols=["id",*names],chunksize=20000):
        raw=chunk[names].to_numpy(dtype=np.float64); result=chunk[["id"]].copy()
        for target,col in zip(TARGETS,("valence_chunks_weighted_mean","arousal_chunks_weighted_mean"),strict=True):
            total=np.zeros(len(chunk))
            for model,state in models[target]:
                z=torch.tensor((raw-np.asarray(state["input_mean"]))/np.asarray(state["input_scale"]),dtype=torch.float32)
                total+=(predict(model,z).numpy()*state["target_scale"]+state["target_mean"])/len(models[target])
            result[col]=total
        output.append(result)
    result=pd.concat(output,ignore_index=True)
    if args.template:
        template=pd.read_csv(args.template,usecols=["id"])
        if set(template.id)!=set(result.id): raise ValueError("Template IDs differ.")
        result=result.set_index("id").loc[template.id].reset_index()
    args.output.parent.mkdir(parents=True,exist_ok=True); result.to_csv(args.output,index=False,float_format="%.12g")


def main() -> None:
    base=Path(__file__).resolve().parent; parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True); tr=sub.add_parser("train")
    tr.add_argument("--data",type=Path,default=base/"emobank_train.parquet"); tr.add_argument("--output",type=Path,required=True)
    tr.add_argument("--embedding-dim",type=int,choices=(4,8),required=True); tr.add_argument("--n-bins",type=int,default=16)
    tr.add_argument("--seed",type=int,default=42); tr.add_argument("--epochs",type=int,default=100); tr.add_argument("--threads",type=int,default=4)
    pr=sub.add_parser("predict"); pr.add_argument("--models",type=Path,required=True); pr.add_argument("--input",type=Path,default=base/"x_test_final.csv")
    pr.add_argument("--template",type=Path,default=base/"y_test_zero.csv"); pr.add_argument("--output",type=Path,required=True); pr.add_argument("--threads",type=int,default=4)
    args=parser.parse_args(); train(args) if args.command=="train" else infer(args)


if __name__=="__main__": main()
