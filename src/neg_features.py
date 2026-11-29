"""Variables de négation et de contraste calculées sur le texte (préfixe neg2_).

Anglais : lexique NRC VAD v2.1 (recalé (x + 1) / 2, comme les organisateurs).
Français : lexique NRC français (v1, déjà sur 0–1), mots français -> moyenne des scores.

Règles (inspirées de nltk.sentiment.util.mark_negation, réécrites pour les deux langues) :
- portée = mots qui suivent un indice de négation, jusqu'à la ponctuation, un mot de
  contraste ou MAX_SCOPE mots ;
- anglais : « n't » et « cannot » sont développés en « not » AVANT la tokenisation
  (les variables des organisateurs les ratent) ;
- français : « ne / n' » ouvre la portée (ne … pas / plus / jamais / rien …), ainsi que
  sans, non, jamais, aucun(e), rien, ni.
- contraste : on mesure séparément la valence après le dernier mot de contraste.
"""
from __future__ import annotations

import math
import re
from pathlib import Path

import numpy as np

TOKEN = re.compile(r"[^\W\d_]+|\d+(?:[.,]\d+)?|\.{2,}|[^\w\s]")
BREAK = set(".,:;!?…") | {"...", "—", "–", "(", ")", '"', "«", "»"}
MAX_SCOPE = 6
ALPHA_SHIFT = 0.5  # mot nié : v -> 0.5 - ALPHA (v - 0.5)

EN = dict(
    neg={"not", "no", "never", "nothing", "nobody", "none", "nor", "neither", "without", "nowhere", "hardly"},
    contrast={"but", "however", "although", "though", "yet", "nevertheless", "nonetheless", "whereas", "despite"},
)
FR = dict(
    neg={"ne", "n", "sans", "non", "jamais", "aucun", "aucune", "rien", "ni", "nullement"},
    contrast={"mais", "cependant", "pourtant", "toutefois", "néanmoins", "neanmoins", "or", "malgré", "malgre"},
)


def load_en(path: Path) -> dict[str, float]:
    lex = {}
    for line in path.open(encoding="utf-8-sig"):
        c = line.rstrip("\n").split("\t")
        if len(c) != 4 or c[1] == "valence" or " " in c[0]:
            continue
        lex[c[0].lower()] = (float(c[1]) + 1) / 2
    return lex


def load_fr(path: Path) -> dict[str, float]:
    acc: dict[str, list[float]] = {}
    for i, line in enumerate(path.open(encoding="utf-8-sig")):
        c = line.rstrip("\n").split("\t")
        if i == 0 or len(c) < 5:
            continue
        w = c[4].strip().lower()
        if not w or " " in w:
            continue
        acc.setdefault(w, []).append(float(c[1]))
    return {w: float(np.mean(v)) for w, v in acc.items()}


def tokens_en(text: str) -> list[str]:
    t = text.lower().replace("’", "'")
    t = re.sub(r"\bcannot\b", "can not", t)
    t = re.sub(r"\b(won)'t\b", "will not", t)
    t = re.sub(r"\b(can)'t\b", "can not", t)
    t = re.sub(r"n't\b", " not", t)
    return TOKEN.findall(t)


def tokens_fr(text: str) -> list[str]:
    t = text.lower().replace("’", "'")
    return TOKEN.findall(t)


def _mean(x, default):
    return float(np.mean(x)) if len(x) else default


def features(text: str, lang: str, lex: dict[str, float]) -> dict[str, float]:
    cues = EN if lang == "en" else FR
    toks = tokens_en(text) if lang == "en" else tokens_fr(text)
    n = len(toks)
    in_scope = np.zeros(n, bool)
    after_contrast = np.zeros(n, bool)
    n_cue = 0
    left = 0
    last_contrast = -1
    for i, tk in enumerate(toks):
        if tk in BREAK or tk in cues["contrast"]:
            left = 0
            if tk in cues["contrast"]:
                last_contrast = i
            continue
        if left > 0:
            in_scope[i] = True
            left -= 1
        if tk in cues["neg"]:
            n_cue += 1
            left = MAX_SCOPE
    if last_contrast >= 0:
        after_contrast[last_contrast + 1:] = True

    words = [i for i, tk in enumerate(toks) if tk[0].isalpha()]
    hit = [i for i in words if toks[i] in lex and toks[i] not in cues["neg"]]
    v = np.array([lex[toks[i]] for i in hit], dtype=float)
    sc = in_scope[hit] if hit else np.zeros(0, bool)
    ac = after_contrast[hit] if hit else np.zeros(0, bool)
    m_all = _mean(v, 0.5)

    shifted = v.copy()
    shifted[sc] = 0.5 - ALPHA_SHIFT * (v[sc] - 0.5)
    flipped = v.copy()
    flipped[sc] = 1.0 - v[sc]
    # composition : valence décalée, la partie après le dernier contraste compte double
    wts = np.where(ac, 2.0, 1.0)
    composed = float((shifted * wts).sum() / wts.sum()) if len(v) else 0.5

    # dernière proposition (après la dernière ponctuation forte)
    last_break = max([i for i, tk in enumerate(toks[:-1]) if tk in BREAK] + [-1])
    last = [lex[toks[i]] for i in hit if i > last_break]

    nh = max(len(v), 1)
    return {
        "neg2_cue_count_log": math.log1p(n_cue),
        "neg2_present": float(n_cue > 0),
        "neg2_scope_word_frac": float(in_scope[words].mean()) if words else 0.0,
        "neg2_hit_in_scope_frac": float(sc.sum()) / nh,
        "neg2_V_in_scope_mean": _mean(v[sc], 0.5),
        "neg2_V_out_scope_mean": _mean(v[~sc], m_all),
        "neg2_pos_negated_frac": float((v[sc] > 0.6).sum()) / nh,
        "neg2_neg_negated_frac": float((v[sc] < 0.4).sum()) / nh,
        "neg2_V_shift_mean": _mean(shifted, 0.5),
        "neg2_V_flip_mean": _mean(flipped, 0.5),
        "neg2_V_polarity_mass_negated": float((v[sc] - 0.5).sum()) / nh,
        "neg2_contrast_present": float(last_contrast >= 0),
        "neg2_V_after_contrast_mean": _mean(v[ac], m_all),
        "neg2_V_before_contrast_mean": _mean(v[~ac], m_all),
        "neg2_V_composed": composed,
        "neg2_V_last_clause_mean": _mean(last, m_all),
    }


NEG2_COLS = list(features("not good", "en", {"good": 0.9}).keys())


def frame(texts, langs, lex_en, lex_fr):
    import pandas as pd
    rows = [features(t if isinstance(t, str) else "", l, lex_en if l == "en" else lex_fr)
            for t, l in zip(texts, langs)]
    return pd.DataFrame(rows, columns=NEG2_COLS).astype("float32")
