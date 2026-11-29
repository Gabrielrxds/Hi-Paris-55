# Design

Site: "The Emotional Pulse of Democracy" (docs/, GitHub Pages). Mode: Read. Built step by step with the impeccable skill (typeset → layout → colorize → polish); each step is a separate commit so it can be reverted.

## Typography
- **Newsreader** (serif, self-hosted, 400 / 500 / 400 italic): display (h1), section headings (h2), lead paragraphs, key figures.
- **Libre Franklin** (sans, self-hosted, 400 / 600): body, h3/h4, captions, labels, tables, controls, chart text.
- Scale (tokens in styles.css): display clamp(36→56px) · h2 clamp(28→38px) · h3 19px · lead 20px · body 17px / 1.6 · caption 15px · label 13px.
- Sentence case everywhere; no all-caps labels, no eyebrow above headings, no decorative numbering.
- Measure: lead 62ch, body 70ch, captions 80ch. Headings balanced, paragraphs `text-wrap: pretty`.
- Figures and table numbers: lining, tabular numerals.
