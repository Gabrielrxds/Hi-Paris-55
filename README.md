# Parliaments in Perspective

A public GitHub Pages site that explores **model-predicted** valence and arousal in parliamentary
debate. The guiding question is displayed at the top of the site:

> **When elections approach — or a major event interrupts debate — do predicted valence and
> arousal shift in a way that reflects the chamber's collective tone, or do they mainly reveal
> changes in routine, speech genre and transcription conventions?**

The short answer, based on 1,242,708 speeches and 138 anomalous months: the pre-election window is
flat; the British post-election bump is the opening of a new Parliament, not the campaign; US
elections show no significant effect; real shocks are visible, but about a third of anomalies are
procedural genre effects.

## What is in this repository

| Path | Role |
|---|---|
| `docs/` | the static site to publish on GitHub Pages |
| `scripts/export_site_data.py` | anonymous, stdlib-only export from `parl_v1_donnees.xlsx` to `docs/data/` |
| `scripts/anomaly_translations.py` | English wording for public event notes and data descriptions |
| `parl_v1_livrable/` | analysis reports and the synthesis (`SYNTHESE.md`) |
| `README_final_v060.md` | prediction chain and model reproduction details |
| `src/`, `teammate_tabm/` | valence / arousal inference code |

## Method in one minute

1. 214 supplied text-derived variables (NRC VAD, GloVe, context, surface markers).
2. A GoEmotions annotator trained **from scratch** on 28 labels (word + character TF-IDF,
   28 one-vs-rest logistic regressions) produces 28 probabilities. Four sentiment groups
   (12 positive, 11 negative, 4 ambiguous, 1 neutral) each contribute four summaries:
   whole-speech sum and sentence-level mean / min / max → **44 EMO variables**.
3. Nine negation/contrast variables (`neg2_delta`) → valence uses **267** inputs, arousal **258**.
4. An ensemble of **15 TabM models** (5 grouped folds × 3 seeds, eight heads per model) predicts
   V and A on a 0–1 scale.
5. Deduplicated speeches are aggregated by month/semester (word-weighted), decomposed with robust
   STL (period 12), and tested with HAC errors, bootstrap intervals, dated placebos and permutation
   tests. The site reports associations with **predictions**, not measured emotions.

## Preview locally

```bash
python scripts/export_site_data.py
python -m http.server 8765 --directory docs   # http://localhost:8765
```

An Internet connection is needed only for the Plotly CDN; all data are local JSON files.

## Publish

See [`docs/README.md`](docs/README.md). The workflow `.github/workflows/pages.yml` deploys `docs/`
on every push to `jeanmarin` (the default branch) or `main`, once the repository is public and
GitHub Pages is set to *GitHub Actions*. The site is then available at
`https://gabrielrxds.github.io/Hi-Paris-55/`.

> **Warning.** Valence and arousal are predictions (TabM / EmoBank; leaderboard 0.60 / 0.72),
> not human labels. French predictions are not validated. Speech excerpts, repeated formulas and
> the French NRC lexicon are deliberately not published.
