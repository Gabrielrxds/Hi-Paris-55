"""Outils communs de annot_v2 (« créateurs de variables » appris sur de grands jeux externes).

Réutilise de annot_v1 (lecture seule) : découpage en phrases par regex (liste d'abréviations), CCC,
chargement de HanDeSeT, liste des 214 variables. Écrit uniquement dans outputs/annot_v2/.
"""
from __future__ import annotations

import re
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from annot_common import (ROOT, FEATURES, EB_PARQUET, EB_TRAIN_GROUPS, SAMPLE_CSV, EN_SOURCES, NEG_DIR,  # noqa: E402,F401
                          split_sentences, n_words, ccc, load_handeset)

OUT = ROOT / "outputs" / "annot_v2"
MODELS = OUT / "models"
LOGS = OUT / "logs"
for _d in (OUT, MODELS, LOGS):
    _d.mkdir(parents=True, exist_ok=True)
V1 = ROOT / "outputs" / "annot_v1"
EXT = ROOT / "data" / "external"
SEED = 20261129
TOK = r"(?u)\b\w+(?:'\w+)?\b|n't"

EMOTIONS = (EXT / "goemotions" / "emotions.txt").read_text(encoding="utf-8").split()
assert len(EMOTIONS) == 28 and EMOTIONS[-1] == "neutral"
# Regroupement « sentiment » de GoEmotions (sentiment_mapping.json, Demszky et al., 2020)
SENT_GROUPS = {
    "positive": ["amusement", "excitement", "joy", "love", "desire", "optimism", "caring", "pride", "admiration",
                 "gratitude", "relief", "approval"],
    "negative": ["fear", "nervousness", "remorse", "embarrassment", "disappointment", "sadness", "grief", "disgust",
                 "anger", "annoyance", "disapproval"],
    "ambiguous": ["realization", "surprise", "curiosity", "confusion"],
    "neutral": ["neutral"],
}
assert sorted(sum(SENT_GROUPS.values(), [])) == sorted(EMOTIONS)


def norm(s) -> str:
    """Normalisation imposée : minuscules, `\\W+` → espace."""
    return re.sub(r"\W+", " ", str(s).lower()).strip()


def decision(text: str) -> None:
    p = OUT / "decisions.md"
    if not p.exists():
        p.write_text("# annot_v2 — décisions prises en autonomie\n\n", encoding="utf-8")
    with p.open("a", encoding="utf-8") as f:
        f.write(f"- **{datetime.now():%d/%m %H:%M}** — {text}\n")


def progress(text: str) -> None:
    p = OUT / "progress.md"
    if not p.exists():
        p.write_text("# annot_v2 — avancement\n\n", encoding="utf-8")
    with p.open("a", encoding="utf-8") as f:
        f.write(f"- **{datetime.now():%d/%m %H:%M}** — {text}\n")


def emobank_norm_set() -> set[str]:
    return set(pd.read_parquet(EB_PARQUET, columns=["clean_text"]).clean_text.map(norm))


def transform(vec, texts, chunk=20_000):
    """TF-IDF mots + caractères (couple de vectoriseurs ajustés en phase 1), float32, par morceaux."""
    from scipy.sparse import hstack, vstack
    wv, cv = vec
    texts = ["" if not isinstance(t, str) else t for t in texts]
    parts = [hstack([wv.transform(texts[i:i + chunk]), cv.transform(texts[i:i + chunk])]).tocsr().astype(np.float32)
             for i in range(0, len(texts), chunk)]
    return vstack(parts).tocsr() if len(parts) > 1 else parts[0]


def load_tone() -> pd.DataFrame:
    """HanDeSeT : texte (utt1–utt5), motion (`id`), proxy de ton (ton positif ⇔ manual speech == manual motion)."""
    h = load_handeset()
    h["tone"] = (h["manual speech"].astype(int) == h["manual motion"].astype(int)).astype(int)
    return h
