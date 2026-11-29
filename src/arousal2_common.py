"""arousal_v2 : module commun (chemins, journal, variables INT / WAR / EMOA, chargement des blocs).

Variables propres à l'arousal (mission arousal_v2 § 6) :
- INT  (natif FR et EN, sans lexique appris) : ponctuation d'intensité, interjections, intensifs, atténuateurs,
       adresse directe, impératifs, phrases courtes ;
- WAR  (anglais seulement, information) : lexique d'arousal de Warriner, Kuperman & Brysbaert (2013) ;
- EMOA (FR et EN) : arousal attendu à partir des 28 probabilités emo_* (GoEmotions), A(e) = arousal Warriner
       du nom de l'émotion (repli NRC v2.1 pour « caring »).
Sorties : outputs/arousal_v2/ uniquement.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "arousal_v2"
DATA = OUT / "data"
LOGS = OUT / "logs"
for d in (OUT, DATA, LOGS):
    d.mkdir(parents=True, exist_ok=True)
A2 = ROOT / "outputs" / "annot_v2"
CB = A2 / "combos"
EF = ROOT / "outputs" / "emo_fr"
SE = ROOT / "outputs" / "submit_emoneg"
CH1 = ROOT / "Hi!ckathon-Challenge-20261127T194916Z-1-001" / "Hi!ckathon-Challenge"
CH2 = ROOT / "Hi!ckathon-Challenge-20261127T200205Z-1-002" / "Hi!ckathon-Challenge"
X_TEST = CH1 / "x_test_final.csv"
Y_ZERO = CH1 / "y_test_zero.csv"
SAMPLE = CH2 / "sample_x_test.csv"
EN_SOURCES = ("uk_commons", "us_congress")
FR_SOURCES = ("assemblee", "senat")

FEATURES = json.load(open(ROOT / "features_minimal/feature_names.json"))
FEATURES = list(FEATURES.get("features", FEATURES)) if isinstance(FEATURES, dict) else FEATURES
KV = json.load(open(A2 / "kept_vars.json", encoding="utf-8"))["kept"]
EMO = KV["emo"]
NEGC = [c for c in pd.read_parquet(CB / "eb_neg2_delta.parquet").columns if c != "id"]
EMOTIONS = [c[4:] for c in EMO[:28]]
assert len(FEATURES) == 214 and len(EMO) == 44 and len(NEGC) == 9 and len(EMOTIONS) == 28 and EMOTIONS[-1] == "neutral"

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def _append(name, title, msg):
    p = OUT / name
    if not p.exists():
        p.write_text(f"# arousal_v2 — {title}\n\n", encoding="utf-8")
    with p.open("a", encoding="utf-8") as f:
        f.write(f"- **{datetime.now():%d/%m %H:%M}** — {msg}\n")


def progress(msg):
    _append("progress.md", "avancement", msg)
    print(msg, flush=True)


def decision(msg):
    _append("decisions.md", "décisions", msg)
    print("[décision]", msg, flush=True)


# ------------------------------------------------------------------ INT (natif FR et EN)
WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*", re.UNICODE)
SENT = re.compile(r"[^.!?…]+[.!?…]*")
INTERJ = {
    "en": {"oh", "ah", "alas", "bravo", "wow", "hear", "shame", "disgrace", "outrageous", "rubbish", "nonsense",
           "hey", "ha", "aha", "ooh", "ouch", "hooray", "hurrah", "yes", "no", "indeed", "order", "boo", "damn",
           "gosh", "god", "wonderful", "terrible", "absurd", "ridiculous", "scandalous", "appalling"},
    "fr": {"oh", "ah", "hélas", "bravo", "scandale", "honte", "eh", "ouh", "bah", "ben", "hein", "zut", "mince",
           "chiche", "tiens", "voilà", "allons", "ouais", "oui", "non", "parfait", "formidable", "incroyable",
           "inadmissible", "lamentable", "honteux", "scandaleux", "ridicule", "absurde", "démagogie", "démago",
           "mensonge", "menteur", "provocation", "caricature", "assez", "rires", "exclamations", "huées"},
}
INTERJ_PHRASE = {"en": [r"\bhear,? hear\b", r"\bfor shame\b", r"\bmy god\b", r"\bgood heavens\b"],
                 "fr": [r"\bquelle honte\b", r"\bc'est (?:un )?scandal", r"\bn'importe quoi\b", r"\bmon dieu\b",
                        r"\bvous plaisantez\b", r"\btrès bien\b"]}
INTENS = {
    "en": {"very", "really", "absolutely", "utterly", "totally", "completely", "extremely", "incredibly", "so",
           "truly", "deeply", "highly", "terribly", "awfully", "entirely", "thoroughly", "most", "hugely",
           "enormously", "massively", "desperately", "seriously", "particularly", "especially", "never", "always"},
    "fr": {"très", "vraiment", "absolument", "totalement", "complètement", "extrêmement", "tellement", "si",
           "profondément", "parfaitement", "entièrement", "terriblement", "particulièrement", "énormément",
           "fortement", "jamais", "toujours", "tout", "trop", "tant", "infiniment", "radicalement"},
}
HEDGE = {
    "en": {"slightly", "somewhat", "rather", "fairly", "quite", "perhaps", "maybe", "possibly", "probably",
           "partly", "relatively", "moderately", "little", "bit", "mildly", "arguably", "seemingly"},
    "fr": {"peu", "plutôt", "assez", "relativement", "peut-être", "probablement", "éventuellement",
           "légèrement", "partiellement", "quelque", "modérément", "sans", "guère", "presque"},
}
YOU = {"en": {"you", "your", "yours", "yourself", "yourselves"},
       "fr": {"vous", "tu", "toi", "te", "ton", "ta", "tes", "votre", "vos", "vôtre", "t'", "vous-même"}}
IMPER = {"en": re.compile(r"^\s*(?:let(?:'s| me| us)|stop|listen|look|imagine|think|remember|consider|come on|"
                          r"wait|hold on|give|tell|do not|don't|please|get|go|shut)\b", re.I),
         "fr": re.compile(r"^\s*(?:écoutez|regardez|arrêtez|attendez|laissez|allons|soyons|voyons|imaginez|"
                          r"rappelez|dites|répondez|calmez|venez|sachez|reconnaissez|assumez|cessez|taisez|"
                          r"respectez|écoute|arrête|allez|voyez|n'oubliez|ne dites)\b", re.I)}
INT_COLS = ["int_excl_count_log", "int_excl_end", "int_interrobang", "int_rep_punct_log", "int_interj_density",
            "int_intens_density", "int_hedge_density", "int_intens_minus_hedge", "int_you_density",
            "int_imper_sent_frac", "int_short_sent_frac", "int_excl_sent_frac_words"]


def int_one(text: str, lang: str) -> list[float]:
    t = text or ""
    low = t.lower()
    words = [w.replace("’", "'") for w in WORD.findall(low)]
    n = max(len(words), 1)
    sents = [s for s in SENT.findall(t) if WORD.search(s)]
    ns = max(len(sents), 1)
    n_ex = t.count("!")
    interj = sum(w in INTERJ[lang] for w in words) + sum(len(re.findall(p, low)) for p in INTERJ_PHRASE[lang])
    intens = sum(w in INTENS[lang] for w in words)
    hedge = sum(w in HEDGE[lang] for w in words)
    you = sum(w in YOU[lang] or (lang == "fr" and w.startswith("t'")) for w in words)
    imper = sum(bool(IMPER[lang].match(s)) for s in sents)
    short = sum(len(WORD.findall(s)) <= 5 for s in sents)
    ex_words = sum(len(WORD.findall(s)) for s in sents if "!" in s)
    return [np.log1p(n_ex), float(t.rstrip().endswith("!")), float(("?!" in t) or ("!?" in t)),
            np.log1p(len(re.findall(r"[!?]{2,}", t))), interj / n, intens / n, hedge / n, (intens - hedge) / n,
            you / n, imper / ns, short / ns, ex_words / n]


def int_frame(texts, langs) -> pd.DataFrame:
    rows = [int_one(t, l) for t, l in zip(texts, langs)]
    return pd.DataFrame(np.asarray(rows, np.float64), columns=INT_COLS)


# ------------------------------------------------------------------ WAR (Warriner, anglais)
WAR_COLS = ["war_mean", "war_q90", "war_max", "war_frac_high", "war_extremeV_mean", "war_coverage"]
_W = {}


def warriner():
    if not _W:
        w = pd.read_csv(ROOT / "data/external/warriner/Ratings_Warriner_et_al.csv")
        _W["A"] = dict(zip(w.Word.astype(str).str.lower(), (w["A.Mean.Sum"] - 1) / 8))
        _W["V"] = dict(zip(w.Word.astype(str).str.lower(), w["V.Mean.Sum"]))
    return _W["A"], _W["V"]


def war_frame(texts) -> pd.DataFrame:
    A, V = warriner()
    rows = []
    for t in texts:
        words = [w.replace("’", "'") for w in WORD.findall((t or "").lower())]
        a = np.array([A[w] for w in words if w in A], float)
        if len(a) == 0:
            m0 = (4.21 - 1) / 8      # arousal moyen du lexique de Warriner (4,21 sur 1–9) : valeur neutre
            rows.append([m0, m0, m0, 0.0, m0, 0.0])
            continue
        ex = np.array([A[w] for w in words if w in A and abs(V[w] - 5) > 2], float)
        rows.append([a.mean(), np.quantile(a, 0.9), a.max(), float((a > (6 - 1) / 8).mean()),
                     ex.mean() if len(ex) else a.mean(), len(a) / max(len(words), 1)])
    return pd.DataFrame(np.asarray(rows, np.float64), columns=WAR_COLS)


# ------------------------------------------------------------------ EMOA (dérivé d'EMO, FR et EN)
EMOA_COLS = ["emoa_expected", "emoa_high_mass", "emoa_low_mass", "emoa_high_minus_low"]


def emotion_arousal() -> dict:
    A, _ = warriner()
    nrc = pd.read_csv(ROOT / "features_minimal/resources/NRC-VAD-v2.1-official.txt", sep="\t")
    nrc = dict(zip(nrc.term.astype(str), (nrc.arousal + 1) / 2))
    out, src = {}, {}
    for e in EMOTIONS:
        if e in A:
            out[e], src[e] = float(A[e]), "Warriner"
        elif e in nrc:
            out[e], src[e] = float(nrc[e]), "NRC v2.1 (repli)"
        else:
            raise KeyError(e)
    return out, src


def emoa_frame(emo: pd.DataFrame) -> pd.DataFrame:
    ae, _ = emotion_arousal()
    P = emo[[f"emo_{e}" for e in EMOTIONS]].to_numpy(np.float64)
    a = np.array([ae[e] for e in EMOTIONS])
    hi, lo = a > 0.6, a < 0.4
    s = P.sum(1).clip(1e-9)
    F = np.column_stack([(P * a).sum(1) / s, P[:, hi].sum(1), P[:, lo].sum(1), P[:, hi].sum(1) - P[:, lo].sum(1)])
    return pd.DataFrame(F, columns=EMOA_COLS, index=emo.index)


# ------------------------------------------------------------------ blocs
BLOCKS = {"emo": EMO, "neg": NEGC, "yelp": KV["yelp"], "sarc": KV["sarc"], "conc": KV["conc"],
          "emoa": EMOA_COLS, "int": INT_COLS, "war": WAR_COLS}
EN_ONLY = {"yelp", "sarc", "conc", "war"}


def ccc(a, b, w=None):
    a, b = np.asarray(a, float), np.asarray(b, float)
    w = np.ones(len(a)) if w is None else np.asarray(w, float)
    w = w / w.sum()
    ma, mb = (w * a).sum(), (w * b).sum()
    return 2 * (w * (a - ma) * (b - mb)).sum() / ((w * (a - ma) ** 2).sum() + (w * (b - mb) ** 2).sum() + (ma - mb) ** 2)


def md_table(df: pd.DataFrame, digits: int = 4) -> str:
    """Tableau Markdown sans dépendance (tabulate absent du venv)."""
    def f(v):
        if isinstance(v, (float, np.floating)):
            return "" if np.isnan(v) else f"{v:.{digits}f}"
        return str(v)
    lines = ["| " + " | ".join(map(str, df.columns)) + " |", "|" + "---|" * len(df.columns)]
    lines += ["| " + " | ".join(f(v) for v in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join(lines)
