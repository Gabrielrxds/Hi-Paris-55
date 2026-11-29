"""Inférence de bout en bout de la soumission arousal_v2 (évaluation en direct sur 10 000 lignes).

    teammate_tabm/.venv/Scripts/python src/arousal2_infer.py <x.csv> <sortie.csv>

Entrée : même schéma que x_test_final.csv (id, clean_text, source, 214 variables).
1. EMO (44) : EN = annotateur GoEmotions (annot2) ; FR = (A+B)/2 d'emo_fr — même code que submit_emoneg_infer.py ;
2. neg2_delta (9) : neg_features + neg_delta ;
3. valence : chaîne 0,60 inchangée (15 modèles TabM 267, outputs/submit_emoneg/models_trial011/) ;
4. INT / EMOA (selon la variante retenue) : arousal2_common.int_frame / emoa_frame ;
5. arousal : 15 modèles TabM de outputs/arousal_v2/models_<tag>/ (choice.json) ;
6. sortie : id, valence_chunks_weighted_mean, arousal_chunks_weighted_mean, sur 0–1, avec contrôles.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import arousal2_common as C  # noqa: E402
import arousal2_submit as AS  # noqa: E402
import submit_emoneg as S  # noqa: E402


def main(src, dst):
    t0 = time.time()
    x = pd.read_csv(src, dtype={c: np.float64 for c in S.FEATURES} | {"id": np.int64, "clean_text": str, "source": str})
    assert x.id.is_unique and x[S.FEATURES].notna().all().all()
    assert x.source.isin(S.EN_SOURCES + S.FR_SOURCES).all(), "source inconnue"
    x["clean_text"] = x.clean_text.fillna("")
    print(f"lu {len(x)} lignes ({time.time() - t0:.0f} s)", flush=True)
    en = x.source.isin(S.EN_SOURCES).to_numpy()
    emo = pd.DataFrame(np.nan, index=x.index, columns=S.EMO)
    if en.any():
        emo.loc[en, :] = S.emo_en(x.loc[en, "clean_text"]).to_numpy()
    if (~en).any():
        emo.loc[~en, :] = S.emo_fr(x.loc[~en]).to_numpy()
    print(f"EMO EN {en.sum()} / FR {(~en).sum()} ({time.time() - t0:.0f} s)", flush=True)
    neg = S.neg_delta(x.id, x.clean_text, x.source)
    assert (neg.id.to_numpy() == x.id.to_numpy()).all()
    full = pd.concat([x[S.FEATURES], emo, neg[S.NEGC].set_index(x.index)], axis=1)
    assert full[S.COLS].notna().all().all()
    val = S.ens(S.load_models(), full[S.COLS].to_numpy(np.float64))
    print(f"valence (chaîne 0,60) ({time.time() - t0:.0f} s)", flush=True)
    ms = AS.load_models()
    cols = ms[0][1]["features"]
    if any(c in cols for c in C.INT_COLS):
        full = pd.concat([full, C.int_frame(x.clean_text.tolist(), np.where(en, "en", "fr")).set_index(x.index)], axis=1)
    if any(c in cols for c in C.EMOA_COLS):
        full = pd.concat([full, C.emoa_frame(emo)], axis=1)
    assert full[cols].notna().all().all()
    aro = AS.ens(ms, full[cols].to_numpy(np.float64))
    print(f"arousal ({AS.choice()['tag']}, {len(cols)} variables) ({time.time() - t0:.0f} s)", flush=True)
    out = pd.DataFrame({"id": x.id, "valence_chunks_weighted_mean": np.clip(val, 0, 1),
                        "arousal_chunks_weighted_mean": np.clip(aro, 0, 1)})
    assert len(out) == len(x) and (out.id.to_numpy() == x.id.to_numpy()).all() and out.notna().all().all()
    assert out.iloc[:, 1:].ge(0).all().all() and out.iloc[:, 1:].le(1).all().all()
    out.to_csv(dst, index=False)
    print(f"écrit {dst} ({time.time() - t0:.0f} s au total)", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
