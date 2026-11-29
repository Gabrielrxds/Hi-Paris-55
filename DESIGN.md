# Design

Site: "The Emotional Pulse of Democracy" (docs/, GitHub Pages). Mode: Read. Built step by step with the impeccable skill (typeset → layout → colorize → polish); each step is a separate commit so it can be reverted.

## Typography
- **Newsreader** (serif, self-hosted, 400 / 500 / 400 italic): display (h1), section headings (h2), lead paragraphs, key figures.
- **Libre Franklin** (sans, self-hosted, 400 / 600): body, h3/h4, captions, labels, tables, controls, chart text.
- Scale (tokens in styles.css): display clamp(36→56px) · h2 clamp(28→38px) · h3 19px · lead 20px · body 17px / 1.6 · caption 15px · label 13px.
- Sentence case everywhere; no all-caps labels, no eyebrow above headings, no decorative numbering.
- Measure: lead 62ch, body 70ch, captions 80ch. Headings balanced, paragraphs `text-wrap: pretty`.
- Figures and table numbers: lining, tabular numerals.

## Layout
- Spacing scale on a 4 px base (`--space-1` … `--space-24`); sections 96 px above, 64 px below; more space above a heading than below.
- Prose in a 70ch reading column, left-aligned; charts, tables and the events panel use the full 1180 px wrap.
- Boxes (1 px rule, 8 px radius, no shadow) only for interactive or tabular content: charts, tables, events panel, case studies, pipeline steps, data dictionary.
- Text groups (definitions, findings, takeaways, method notes, use case) are unboxed, separated by a top hairline and spacing. No one-sided accent bars.
- Key figures as a quiet row of serif numbers with captions, not stat cards.
- Mobile: the navigation scrolls horizontally inside the header; controls and buttons have 44 px targets.

## Colour
- Neutrals carry the page: paper `#f6f6f3`, surface `#ffffff`, ink `#1b2128`, secondary ink `#4f5a63`, rule `#dcdfdd`, wash `#ecedea`.
- Actions (buttons, links, focus, active tabs) are ink; no decorative accent colour.
- Colour is reserved for the four chambers, in text identification (dots) and in every chart:
  Commons `#1a7f5a` · Congress `#2c5db3` · Assemblée `#b0302b` · Sénat `#d6a21e` (text shade `#8a6512`).
  Validated with the dataviz checker on white: lightness band, chroma floor, normal-vision separation pass; worst colour-blind pair (Assemblée/Commons, deutan ΔE 6.5) is backed by labels and legends, never colour alone.
- Unusual months: filled marker = confirmed by the words, open marker = routine or procedure, grey = unconfirmed.
- Measure scales: valence diverging (slate ↔ ochre, neutral middle), arousal sequential (light grey → ink).

## Finish
- Focus: 2 px ink outline, 3 px offset, on every link, button, select and tab.
- Text selection, scrollbars and caret use the palette.
- `prefers-reduced-motion`: smooth scrolling and transitions off.
- Charts and their data load when their section comes within 600 px of the viewport; nothing is fetched at page open.
- Below 640 px, in-chart titles are dropped (the page headings and captions carry them) and axis labels are shortened.
