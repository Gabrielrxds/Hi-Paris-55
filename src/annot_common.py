"""Outils communs de annot_v1 (annotateurs externes entraînés à partir de zéro).

Chemins, correspondance des labels ParlaSent, découpage en phrases par regex,
textes HanDeSeT, extraction des 214 variables par le CLI `features_minimal`
(écrit ses fichiers temporaires dans outputs/annot_v1/tmp, jamais ailleurs).
"""
from __future__ import annotations

import csv
import json
import math
import os
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "annot_v1"
TMP = OUT / "tmp"
LOGS = OUT / "logs"
for _d in (OUT, TMP, LOGS):
    _d.mkdir(parents=True, exist_ok=True)

EXT = ROOT / "data" / "external"
PS_TRAIN = EXT / "parlasent" / "ParlaSent_EN.jsonl"
PS_TEST = EXT / "parlasent" / "ParlaSent_EN_test.jsonl"
HANDESET = EXT / "handeset" / "HanDeSeT.csv"
EB_PARQUET = ROOT / "data" / "emobank_214.parquet"
EB_TRAIN_GROUPS = ROOT / "teammate_tabm" / "tabm_minimal" / "emobank_train.parquet"
X_TRAIN_CSV = ROOT / "Hi!ckathon-Challenge-20261127T200205Z-1-002" / "Hi!ckathon-Challenge" / "x_train_final.csv"
SAMPLE_CSV = ROOT / "Hi!ckathon-Challenge-20261127T200205Z-1-002" / "Hi!ckathon-Challenge" / "sample_x_test.csv"
NEG_DIR = ROOT / "outputs" / "neg_v1"
EN_SOURCES = ("uk_commons", "us_congress")

FEATURES: list[str] = json.loads((ROOT / "features_minimal" / "feature_names.json").read_text(encoding="utf-8"))
if isinstance(FEATURES, dict):
    FEATURES = list(FEATURES.get("features", FEATURES))
assert len(FEATURES) == 214

LAB6 = {"Negative": 0.0, "M_Negative": 0.25, "N_Neutral": 0.45, "P_Neutral": 0.55, "M_Positive": 0.75, "Positive": 1.0}
LAB3 = {"Negative": 0, "Neutral": 1, "Positive": 2}


def decision(text: str) -> None:
    """Ajoute une décision horodatée à outputs/annot_v1/decisions.md."""
    p = OUT / "decisions.md"
    if not p.exists():
        p.write_text("# annot_v1 — décisions prises en autonomie\n\n", encoding="utf-8")
    with p.open("a", encoding="utf-8") as f:
        f.write(f"- **{datetime.now():%d/%m %H:%M}** — {text}\n")


# --------------------------------------------------------------------------- #
# Découpage en phrases (regex uniquement)
# --------------------------------------------------------------------------- #
_SPLIT = re.compile(r"(?<=[.!?])\s+")
_SEMI = re.compile(r"(?<=;)\s+")
_WORD = re.compile(r"\w+(?:'\w+)?", re.UNICODE)


def n_words(t: str) -> int:
    return len(_WORD.findall(t))


_ABBR = re.compile(r"(?:\b(?:Mr|Mrs|Ms|Dr|hon|Hon|Rt|rt|St|No|no|Gen|Col|Lt|Sgt|Prof|Sen|Rep|Gov|Jr|Sr|vs|etc|e\.g|i\.e|U\.S|U\.K|a\.m|p\.m)\.|\b[A-Z]\.)$")


def _merge_abbr(parts: list[str]) -> list[str]:
    """Recolle les morceaux coupés après une abréviation (« Mr. Speaker », « my hon. Friend »)."""
    out = []
    for p in parts:
        if out and _ABBR.search(out[-1]):
            out[-1] = out[-1] + " " + p
        else:
            out.append(p)
    return out


def split_sentences(text: str) -> list[str]:
    """`(?<=[.!?])\\s+` (sans couper après Mr., hon., etc.), puis repli sur `;` pour les phrases de plus de 60 mots."""
    if not isinstance(text, str) or not text.strip():
        return [""]
    out = []
    for s in _merge_abbr(_SPLIT.split(text.strip())):
        s = s.strip()
        if not s:
            continue
        if n_words(s) > 60:
            out.extend(p.strip() for p in _SEMI.split(s) if p.strip())
        else:
            out.append(s)
    return out or [text.strip()]


# --------------------------------------------------------------------------- #
# Jeux externes
# --------------------------------------------------------------------------- #
def load_parlasent() -> tuple[pd.DataFrame, pd.DataFrame]:
    tr = pd.read_json(PS_TRAIN, lines=True)
    te = pd.read_json(PS_TEST, lines=True)
    tr["y"] = tr["reconciliation"].map(LAB6)
    te["y"] = te["annotator1"].map(LAB6)
    tr["y3"] = tr["label"].map(LAB3)
    te["y3"] = te["label"].map(LAB3)
    assert tr.y.notna().all() and te.y.notna().all() and tr.y3.notna().all() and te.y3.notna().all()
    return tr, te


def load_handeset() -> pd.DataFrame:
    h = pd.read_csv(HANDESET)
    utts = ["utt1", "utt2", "utt3", "utt4", "utt5"]
    h["text"] = h[utts].fillna("").astype(str).apply(lambda r: " ".join(u.strip() for u in r if u.strip()), axis=1)
    h["y_manual"] = h["manual speech"].astype(int)
    return h


# --------------------------------------------------------------------------- #
# 214 variables par le CLI features_minimal (fidélité vérifiée en fe_v1)
# --------------------------------------------------------------------------- #
def run_features_minimal(texts: list[str], tag: str, n_jobs: int | None = None) -> pd.DataFrame:
    n = len(texts)
    n_jobs = max(1, min(n_jobs or max(1, (os.cpu_count() or 2) - 2), n))
    bounds = np.linspace(0, n, n_jobs + 1).astype(int)
    procs, outs = [], []
    t0 = time.time()
    for i in range(n_jobs):
        a, b = bounds[i], bounds[i + 1]
        inp, out = TMP / f"{tag}_{i:02d}_in.csv", TMP / f"{tag}_{i:02d}_out.csv"
        with inp.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, quoting=csv.QUOTE_ALL)
            w.writerow(["clean_text"])
            for t in texts[a:b]:
                w.writerow(["" if t is None or (isinstance(t, float) and math.isnan(t)) else str(t)])
        procs.append(subprocess.Popen([sys.executable, "-m", "features_minimal", "--input", str(inp), "--output", str(out)],
                                      cwd=str(ROOT), stdout=subprocess.PIPE, stderr=subprocess.PIPE))
        outs.append((out, b - a, inp))
    frames = []
    for p, (out, size, inp) in zip(procs, outs):
        _, se = p.communicate()
        if p.returncode != 0:
            raise RuntimeError(f"features_minimal a échoué : {se.decode('utf-8', 'replace')[-2000:]}")
        df = pd.read_csv(out, dtype=np.float32)
        assert len(df) == size and list(df.columns) == FEATURES
        frames.append(df)
        inp.unlink(missing_ok=True)
        out.unlink(missing_ok=True)
    print(f"[features_minimal] {tag}: {n} textes, {n_jobs} processus, {time.time() - t0:.1f} s", flush=True)
    return pd.concat(frames, ignore_index=True)


def ccc(a, b, w=None) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    w = np.ones(len(a)) if w is None else np.asarray(w, float)
    w = w / w.sum()
    ma, mb = (w * a).sum(), (w * b).sum()
    va, vb = (w * (a - ma) ** 2).sum(), (w * (b - mb) ** 2).sum()
    return 2 * (w * (a - ma) * (b - mb)).sum() / (va + vb + (ma - mb) ** 2)
