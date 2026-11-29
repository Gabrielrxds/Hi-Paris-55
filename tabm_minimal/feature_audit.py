"""Streaming feature audit for EmoBank annotations and political x_train."""
from __future__ import annotations
import argparse,json
from pathlib import Path
import numpy as np,pandas as pd,pyarrow.parquet as pq

def family(col:str)->str:
    if col.startswith('nrc_'):return 'B_NRC'
    if col.startswith('glove_mean_'):return 'D_GloVe'
    if col.startswith('native_'):return 'F_native'
    if col.startswith('en_'):return 'G_english'
    if col.startswith('ctx_'):return 'H_context'
    return 'A_style'

def reservoir_step(old:np.ndarray,new:np.ndarray,limit:int,rng:np.random.Generator)->np.ndarray:
    keep=min(limit,len(old)+len(new));old_n=int(rng.hypergeometric(len(old),len(new),keep)) if len(old) else 0
    a=old[rng.choice(len(old),old_n,replace=False)] if old_n else old[:0]
    n=keep-old_n;b=new[rng.choice(len(new),n,replace=False)] if n else new[:0]
    return np.concatenate((a,b),axis=0)

def main()->None:
    base=Path(__file__).resolve().parent;p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--emobank',type=Path,default=base/'emobank_train.parquet');p.add_argument('--political',type=Path,default=base/'x_train_final.csv')
    p.add_argument('--output',type=Path,default=base/'experiments/feature_audit');p.add_argument('--sample-rows',type=int,default=100000);p.add_argument('--seed',type=int,default=42)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    meta=pq.read_metadata(a.emobank).metadata or {};cols=json.loads(meta[b'feature_names']);
    emo=pd.read_parquet(a.emobank,columns=cols)
    if len(cols)!=214:raise ValueError(f'Expected 214 predictors, found {len(cols)}')
    # Exact full-file counters; quantiles, modes and correlations use a seeded sample.
    count=0;missing=np.zeros(len(cols),dtype=np.int64);nonfinite=np.zeros(len(cols),dtype=np.int64);zeros=np.zeros(len(cols),dtype=np.int64)
    sums=np.zeros(len(cols));sumsq=np.zeros(len(cols));mins=np.full(len(cols),np.inf);maxs=np.full(len(cols),-np.inf)
    sample=np.empty((0,len(cols)),dtype=np.float32);rng=np.random.default_rng(a.seed)
    for chunk in pd.read_csv(a.political,usecols=cols,chunksize=50000):
        arr=chunk.to_numpy(dtype=np.float32);count+=len(arr)
        missing+=np.isnan(arr).sum(axis=0);nonfinite+=np.isinf(arr).sum(axis=0)
        valid=np.isfinite(arr);safe=np.where(valid,arr,0.0)
        sums+=safe.sum(axis=0,dtype=np.float64);sumsq+=(safe.astype(np.float64)**2).sum(axis=0)
        zeros+=((arr==0)&valid).sum(axis=0);mins=np.minimum(mins,np.where(valid,arr,np.inf).min(axis=0));maxs=np.maximum(maxs,np.where(valid,arr,-np.inf).max(axis=0))
        sample=reservoir_step(sample,arr,a.sample_rows,rng)
    pol=pd.DataFrame(sample,columns=cols)
    emo_arr=emo.to_numpy(dtype=np.float64);emo_stats=[]
    for col in cols:
        v=emo[col].to_numpy(dtype=np.float64);v=v[np.isfinite(v)]
        emo_stats.append({'feature':col,'source':'EmoBank','n':len(v),'missing':int(emo[col].isna().sum()),'nonfinite':int(np.isinf(emo[col].to_numpy(dtype=np.float64)).sum()),
            'zero_fraction':float(np.mean(v==0)) if len(v) else np.nan,'mean':float(np.mean(v)) if len(v) else np.nan,'std':float(np.std(v)) if len(v) else np.nan,
            'q01':float(np.quantile(v,.01)) if len(v) else np.nan,'q05':float(np.quantile(v,.05)) if len(v) else np.nan,'q50':float(np.quantile(v,.5)) if len(v) else np.nan,
            'q95':float(np.quantile(v,.95)) if len(v) else np.nan,'q99':float(np.quantile(v,.99)) if len(v) else np.nan,'min':float(np.min(v)) if len(v) else np.nan,'max':float(np.max(v)) if len(v) else np.nan,
            'sample_mode_fraction':float(pd.Series(v).value_counts(normalize=True).iloc[0]) if len(v) else np.nan})
    pol_stats=[]
    for j,col in enumerate(cols):
        sv=pol[col].to_numpy(dtype=np.float64);sv=sv[np.isfinite(sv)]
        var=max(float(sumsq[j]/max(count-missing[j]-nonfinite[j],1)-(sums[j]/max(count-missing[j]-nonfinite[j],1))**2),0.)
        pol_stats.append({'feature':col,'source':'x_train','n':count,'missing':int(missing[j]),'nonfinite':int(nonfinite[j]),
            'zero_fraction':float(zeros[j]/max(count-missing[j]-nonfinite[j],1)),'mean':float(sums[j]/max(count-missing[j]-nonfinite[j],1)),
            'std':float(np.sqrt(var)),'q01':float(np.quantile(sv,.01)),'q05':float(np.quantile(sv,.05)),'q50':float(np.quantile(sv,.5)),
            'q95':float(np.quantile(sv,.95)),'q99':float(np.quantile(sv,.99)),'min':float(mins[j]),'max':float(maxs[j]),
            'sample_mode_fraction':float(pol[col].value_counts(normalize=True,dropna=False).iloc[0]) if len(pol) else np.nan})
    stats=pd.DataFrame(emo_stats+pol_stats);stats['family']=stats.feature.map(family);stats.to_csv(a.output/'feature_stats.csv',index=False)
    corr=pol.corr(method='spearman');pair_rows=[]
    for i in range(len(cols)):
        for j in range(i+1,len(cols)):
            r=corr.iat[i,j]
            if np.isfinite(r) and abs(r)>=.95:pair_rows.append({'feature_a':cols[i],'feature_b':cols[j],'spearman':float(r),'abs_spearman':float(abs(r)),'sample_exact':bool(np.array_equal(pol.iloc[:,i].to_numpy(),pol.iloc[:,j].to_numpy(),equal_nan=True))})
    pairs=pd.DataFrame(pair_rows).sort_values('abs_spearman',ascending=False) if pair_rows else pd.DataFrame(columns=['feature_a','feature_b','spearman','abs_spearman','sample_exact'])
    # Confirm sample-identical pairs on every x_train row by chunked exact equality.
    exact_candidates=pairs.loc[pairs.sample_exact,['feature_a','feature_b']].values.tolist();confirmed=[]
    if exact_candidates:
        needed=sorted(set(sum(exact_candidates,[]))); candidate_values={tuple(pair):True for pair in exact_candidates}
        for chunk in pd.read_csv(a.political,usecols=needed,chunksize=50000):
            for x,y in exact_candidates:
                if candidate_values[(x,y)] and not np.array_equal(chunk[x].to_numpy(),chunk[y].to_numpy(),equal_nan=True):candidate_values[(x,y)]=False
        confirmed=[{'feature_a':x,'feature_b':y,'confirmed_full_x_train':ok} for (x,y),ok in candidate_values.items()]
    pairs['confirmed_full_x_train']=False
    for row in confirmed:pairs.loc[(pairs.feature_a==row['feature_a'])&(pairs.feature_b==row['feature_b']),'confirmed_full_x_train']=row['confirmed_full_x_train']
    pairs.to_csv(a.output/'spearman_pairs.csv',index=False)
    identical=pairs[pairs.confirmed_full_x_train][['feature_a','feature_b','spearman']].copy();identical.to_csv(a.output/'identical_features.csv',index=False)
    emo_corr=emo.corr(method='spearman');emo_pairs=[]
    for i in range(len(cols)):
        for j in range(i+1,len(cols)):
            r=emo_corr.iat[i,j]
            if np.isfinite(r) and abs(r)>=.95:
                left=emo.iloc[:,i].to_numpy();right=emo.iloc[:,j].to_numpy()
                emo_pairs.append({'feature_a':cols[i],'feature_b':cols[j],'spearman':float(r),'abs_spearman':float(abs(r)),
                    'strictly_identical':bool(np.array_equal(left,right,equal_nan=True))})
    epairs=pd.DataFrame(emo_pairs,columns=['feature_a','feature_b','spearman','abs_spearman','strictly_identical'])
    if len(epairs):epairs=epairs.sort_values('abs_spearman',ascending=False)
    epairs.to_csv(a.output/'emobank_spearman_pairs.csv',index=False)
    fam=stats.groupby(['source','family'],as_index=False).agg(features=('feature','count'),mean_zero_fraction=('zero_fraction','mean'),mean_missing_fraction=('missing',lambda s:float(s.sum())/max(count*len(s),1)),mean_std=('std','mean'))
    fam.to_csv(a.output/'family_stats.csv',index=False)
    info={'political_rows_scanned':count,'political_correlation_sample_rows':len(pol),'features':len(cols),
        'political_features_at_least_95pct_same_value_sample':int((stats.query("source=='x_train'").sample_mode_fraction>=.95).sum()),
        'political_features_at_least_99pct_same_value_sample':int((stats.query("source=='x_train'").sample_mode_fraction>=.99).sum()),
        'pairs_abs_spearman_ge_098_sample':int((pairs.abs_spearman>=.98).sum()),'pairs_abs_spearman_ge_095_sample':int(len(pairs)),
        'emobank_pairs_abs_spearman_ge_098':int((epairs.abs_spearman>=.98).sum()),'emobank_pairs_abs_spearman_ge_095':int(len(epairs)),
        'emobank_strictly_identical_pairs':int(epairs.strictly_identical.sum()) if len(epairs) else 0,
        'full_x_train_identical_pairs':int(pairs.confirmed_full_x_train.sum()),'sample_seed':a.seed,
        'nrc_zero_coverage_checks':{}}
    if 'nrc_word_coverage' in pol:
        zero=pol.nrc_word_coverage==0
        for col in [c for c in cols if c.startswith('nrc_') and c.endswith('_mean')]:
            info['nrc_zero_coverage_checks'][col]={'rows_sampled':int(zero.sum()),'fraction_equal_0_5':float(np.mean(np.isclose(pol.loc[zero,col],.5))) if zero.any() else None}
    (a.output/'audit_summary.json').write_text(json.dumps(info,indent=2),encoding='utf-8')
    print(json.dumps(info,indent=2));print('Top correlations:');print(pairs.head(25).to_string(index=False))

if __name__=='__main__':main()
