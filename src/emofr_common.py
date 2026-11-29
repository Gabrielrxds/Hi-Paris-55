"""Outils communs de emo_fr (variables EMO pour les discours FRANÇAIS, routes A et B).

Réutilise en lecture seule annot_v2 (annotateur EMO anglais, agrégations de block_features) et annot_v1
(découpage en phrases anglais). Écrit uniquement dans outputs/emo_fr/.
"""
from __future__ import annotations

import ctypes
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from annot2_common import ROOT, FEATURES, EN_SOURCES, EMOTIONS, SENT_GROUPS, SEED, transform, n_words, ccc  # noqa: E402,F401

OUT = ROOT / "outputs" / "emo_fr"
MODELS = OUT / "models"
LOGS = OUT / "logs"
DATA = OUT / "data"
for _d in (OUT, MODELS, LOGS, DATA):
    _d.mkdir(parents=True, exist_ok=True)

FR_SOURCES = ("assemblee", "senat")
CH = ROOT / "Hi!ckathon-Challenge-20261127T194916Z-1-001" / "Hi!ckathon-Challenge"
X_TEST = CH / "x_test_final.csv"
Y_ZERO = CH / "y_test_zero.csv"
X_TRAIN = ROOT / "Hi!ckathon-Challenge-20261127T200205Z-1-002" / "Hi!ckathon-Challenge" / "x_train_final.csv"
SAMPLE = ROOT / "Hi!ckathon-Challenge-20261127T200205Z-1-002" / "Hi!ckathon-Challenge" / "sample_x_test.csv"
EUROPARL = ROOT / "data" / "external" / "europarl" / "europarl_en-fr_part0.parquet"
EMO_JOBLIB = ROOT / "outputs" / "annot_v2" / "models" / "emo.joblib"
EMO = json.load(open(ROOT / "outputs" / "annot_v2" / "kept_vars.json", encoding="utf-8"))["kept"]["emo"]
GROUP_FULL = [f"emo_g{g}_full" for g in SENT_GROUPS]
assert len(EMO) == 44

# Entrées de la route A : variables calculées sur la traduction anglaise (colonne « Text / resource » du
# dictionnaire : « English text + NRC VAD », « English text + GloVe », « English text_en »).
ROUTE_A_PREFIX = ("nrc_", "glove_", "en_", "ctx_")
ROUTE_A_INPUTS = [c for c in FEATURES if c.startswith(ROUTE_A_PREFIX)]
assert len(ROUTE_A_INPUTS) == 148, len(ROUTE_A_INPUTS)

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass


def _log(name: str, title: str, text: str) -> None:
    p = OUT / name
    if not p.exists():
        p.write_text(f"# emo_fr — {title}\n\n", encoding="utf-8")
    with p.open("a", encoding="utf-8") as f:
        f.write(f"- **{datetime.now():%d/%m %H:%M}** — {text}\n")


def decision(text: str) -> None:
    _log("decisions.md", "décisions prises en autonomie", text)


def progress(text: str) -> None:
    _log("progress.md", "avancement", text)


def avail_gb() -> float:
    class M(ctypes.Structure):
        _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong), ("tot", ctypes.c_ulonglong), ("av", ctypes.c_ulonglong),
                    ("tp", ctypes.c_ulonglong), ("ap", ctypes.c_ulonglong), ("tv", ctypes.c_ulonglong), ("avv", ctypes.c_ulonglong),
                    ("e", ctypes.c_ulonglong)]
    m = M(); m.l = ctypes.sizeof(M)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.av / 1e9


# --------------------------------------------------------------------------- #
# Normalisation (Europarl tokenise les apostrophes : « qu' il », « minute' s »)
# --------------------------------------------------------------------------- #
_APOS = re.compile(r"(\w)' (\w)")


def norm_apos(s: str) -> str:
    s = str(s).replace("’", "'")
    return _APOS.sub(r"\1'\2", s)


# --------------------------------------------------------------------------- #
# Découpage en phrases FRANÇAIS (regex ; ne pas couper après M., Mme, MM., art., n°…)
# --------------------------------------------------------------------------- #
_SPLIT = re.compile(r"(?<=[.!?…])\s+")
_SEMI = re.compile(r"(?<=;)\s+")
_ABBR_FR = re.compile(
    r"(?:\b(?:M|MM|Mme|Mmes|Mlle|Mlles|Me|Dr|Pr|St|Ste|art|Art|arts|al|alin|chap|cf|Cf|p|pp|n|N|no|No|nos|n°|vol|av|apr|"
    r"J\.-C|etc|env|min|max|éd|coll|Cie|fig|ex|resp|sq|sqq|op|cit|ibid|janv|févr|sept|oct|nov|déc)\.|\b[A-Z]\.|n°\.?)$")


def _merge(parts, abbr):
    out = []
    for p in parts:
        if out and abbr.search(out[-1]):
            out[-1] = out[-1] + " " + p
        else:
            out.append(p)
    return out


def split_sentences_fr(text: str) -> list[str]:
    """Même logique que annot_common.split_sentences (anglais) : coupe après . ! ? (sauf abréviations),
    puis repli sur `;` au-delà de 60 mots."""
    if not isinstance(text, str) or not text.strip():
        return [""]
    out = []
    for s in _merge(_SPLIT.split(text.strip()), _ABBR_FR):
        s = s.strip()
        if not s:
            continue
        if n_words(s) > 60:
            out.extend(p.strip() for p in _SEMI.split(s) if p.strip())
        else:
            out.append(s)
    return out or [text.strip()]


def sentence_table_fr(texts):
    texts = [norm_apos(t) if isinstance(t, str) else "" for t in texts]
    sents = [split_sentences_fr(t) for t in texts]
    flat = [s for ss in sents for s in ss]
    owner = np.repeat(np.arange(len(texts)), [len(ss) for ss in sents])
    w = np.array([max(n_words(s), 1) for s in flat], float)
    return texts, flat, owner, w


def emo_from_probs(pf: np.ndarray, ps: np.ndarray, owner: np.ndarray, n: int) -> pd.DataFrame:
    """Agrégation identique à annot2_features.block_features (bloc emo) à partir des probabilités
    texte entier (pf, n × 28) et phrases (ps, n_phrases × 28)."""
    F = {}
    for j, e in enumerate(EMOTIONS):
        F[f"emo_{e}"] = pf[:, j]
    for g, members in SENT_GROUPS.items():
        idx = [EMOTIONS.index(e) for e in members]
        F[f"emo_g{g}_full"] = pf[:, idx].sum(1)
        s = pd.DataFrame({"o": owner, "v": ps[:, idx].sum(1)}).groupby("o").v
        for k, v in (("mean", s.mean()), ("min", s.min()), ("max", s.max())):
            F[f"emo_g{g}_{k}"] = v.reindex(range(n)).to_numpy()
    df = pd.DataFrame(F)
    assert list(df.columns) == EMO
    return df


def logit(p, eps=1e-5):
    p = np.clip(p, eps, 1 - eps)
    return np.log(p / (1 - p))


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))
