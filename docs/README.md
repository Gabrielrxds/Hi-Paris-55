# Site GitHub Pages — Parliaments in Perspective

A single-page, English-language static explorer of **model predictions** of valence (V) and
arousal (A) in the House of Commons (UK) and Congress (US), with a research question at the top
and a detailed methodology section.

## Contents

- `index.html` — the page: research question, short answer, data, methodology, elections,
  interactive month × year calendar of major events, long-run context, takeaways, NRC check,
  limits.
- `assets/styles.css`, `assets/app.js` — responsive styles and Plotly.js rendering (Plotly 2.35.2
  loaded from a CDN).
- `data/*.json` — **aggregated** results exported from `parl_v1_donnees.xlsx`.
- `.nojekyll` — prevents Jekyll from transforming the static files.

## Regenerate the data

From the repository root:

```bash
python scripts/export_site_data.py
python scripts/merge_french_data.py   # adds the National Assembly and the Senate from data_fr/
```

The script reads only a whitelist of sheets and writes `docs/data/*.json`. It uses the Python
standard library only. `scripts/anomaly_translations.py` supplies the English event notes and
English sheet descriptions so that the public page is readable in one language.

**Not exported:** `nrc_examples` (speech excerpts), `doublons_top20` (repeated formulas extracted
from speeches), the workbook itself, and the French NRC lexicon (academic use only). The
`top_terms` field of the anomalies sheet (n-grams from speeches) is removed at export time.

## Check locally

```bash
python -m http.server 8765 --directory docs
# open http://localhost:8765
```

Internet access is required only to load Plotly from the CDN. Data are entirely local: no other
network calls are made.

## Publish

The site is deployed by `.github/workflows/pages.yml`:

1. Make the repository public (GitHub Pages is not available for private repositories on a free account).
2. In *Settings → Pages → Build and deployment*, set **Source: GitHub Actions**.
3. Push to `jeanmarin` (the current default branch) or `main`, or run the workflow manually.

The workflow uploads the whole `docs/` directory on every push. The resulting URL is
`https://gabrielrxds.github.io/Hi-Paris-55/`. A branch-based deployment (*Deploy from a branch →
`jeanmarin`, folder `/docs`*) would also work, but is not needed with the workflow in place.

## Editorial note

V and A are model predictions on a 0–1 scale, not human labels. The site says so in the hero and
in the Limits section. French results are flagged as unvalidated and are not used for level
comparisons. No speech excerpt is present in the published JSON files.
