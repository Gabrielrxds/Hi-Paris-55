#!/usr/bin/env python3
"""Export aggregated sheets from parl_v1_donnees.xlsx into docs/data/.

Only explicitly whitelisted sheets are exported. Speech excerpts
(``nrc_exemples``) and repeated formulas (``doublons_top20``) are deliberately
excluded: the GitHub Pages site is public.
"""

from __future__ import annotations

import json
import re
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from anomaly_translations import (
    COMPOSITION_EN,
    DESCRIPTIONS_EN,
    EVENT_EN,
    EXCLUDED_EN,
    SUPPORT_EN,
)

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "parl_v1_donnees.xlsx"
OUT = ROOT / "docs" / "data"

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}

# Publishable sheets: aggregates only, no speech sentences.
ALLOWED = [
    "LISEZ_MOI",
    "series_mois",
    "series_semestre",
    "series_choix_granularite",
    "tendances",
    "stl_mensuel",
    "elections_fenetre",
    "elections_placebo",
    "elections_trous",
    "elections_texte_uk",
    "anomalies",
    "periodicite",
    "autocorrelation",
    "profil_saisonnier",
    "nrc_ecart",
    "nrc_ecart_semestre",
    "nrc_formules",
    "nrc_contrib_uk",
    "nrc_contrib_us",
    "nrc_contrib_uk_moins_us",
    "eda",
    "eda_par_an",
    "eda_mots_distinctifs",
    "doublons",
]

# Deliberately excluded: nrc_exemples (text), doublons_top20 (formulas).
EXCLUDED = {
    "nrc_exemples": "extraits de discours",
    "doublons_top20": "formules répétées extraites de discours",
}


def slug(name: str) -> str:
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", ascii_name.lower()).strip("_") + ".json"


def compact_number(value: float) -> float | int:
    if value != value or value in (float("inf"), float("-inf")):
        return None
    if abs(value) < 1e-14:
        return 0
    if float(value).is_integer() and abs(value) < 1e15:
        return int(value)
    return float(f"{value:.6g}")


def cell_text(cell: ET.Element) -> str:
    inline = cell.find("m:is", NS)
    if inline is not None:
        return "".join(t.text or "" for t in inline.iter() if t.tag.endswith("}t")).strip()
    value = cell.find("m:v", NS)
    return "" if value is None or value.text is None else value.text.strip()


def col_index(ref: str) -> int:
    letters = re.match(r"[A-Z]+", ref).group()
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_sheet(zf: zipfile.ZipFile, path: str, shared: list[str]) -> list[dict]:
    root = ET.fromstring(zf.read(path))
    rows = root.findall(".//m:sheetData/m:row", NS)
    if not rows:
        return []

    header_cells = rows[0].findall("m:c", NS)
    headers = {}
    for cell in header_cells:
        text = cell_text(cell)
        if text:
            headers[col_index(cell.get("r"))] = text
    if not headers:
        return []

    records = []
    for row in rows[1:]:
        values = {}
        for cell in row.findall("m:c", NS):
            idx = col_index(cell.get("r"))
            if idx not in headers:
                continue
            key = headers[idx]
            kind = cell.get("t")
            text = cell_text(cell)
            if kind == "inlineStr" or kind == "str" or kind == "s":
                if kind == "s" and text.isdigit():
                    text = shared[int(text)]
                values[key] = re.sub(r"\s+", " ", text).strip()
            elif kind == "b":
                values[key] = bool(int(text))
            elif text == "":
                values[key] = None
            else:
                try:
                    values[key] = compact_number(float(text))
                except ValueError:
                    values[key] = text
        if any(v not in (None, "") for v in values.values()):
            records.append(values)
    return records


def sanitize(name: str, records: list[dict]) -> list[dict]:
    if name == "anomalies":
        for record in records:
            # The workbook dictionary flags this sheet as containing excerpts:
            # distinctive words (n-grams from speeches) are not published.
            record.pop("top_terms", None)
            note = record.pop("fait proposé", "")
            record["proposed_event"] = EVENT_EN.get(note, note)
            record["support"] = SUPPORT_EN.get(record.pop("appui", ""), "unclassified")
            record["composition_note"] = COMPOSITION_EN.get(
                record.pop("composition", ""), "no"
            )
    return records


def main() -> None:
    if not XLSX.exists():
        raise SystemExit(f"File not found: {XLSX}")

    OUT.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(XLSX) as zf:
        shared = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            shared = [
                "".join(t.text or "" for t in si.iter() if t.tag.endswith("}t"))
                for si in sroot.findall("m:si", NS)
            ]

        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        targets = {rel.get("Id"): rel.get("Target") for rel in rels}
        paths = {}
        for sheet in wb.find("m:sheets", NS):
            rid = sheet.get(f"{{{NS['r']}}}id")
            target = targets[rid].lstrip("/")
            paths[sheet.get("name")] = target if target.startswith("xl/") else f"xl/{target}"

        dictionary = {}
        for record in read_sheet(zf, paths["LISEZ_MOI"], shared):
            element, description = record.get("élément", ""), record.get("description", "")
            if element and "Ne pas publier" not in description and element != "Confidentialité":
                dictionary[element] = description

        manifest = []
        for name in ALLOWED:
            if name not in paths:
                raise SystemExit(f"Expected sheet missing from workbook: {name}")
            records = sanitize(name, read_sheet(zf, paths[name], shared))
            filename = slug(name)
            (OUT / filename).write_text(
                json.dumps(records, ensure_ascii=False, separators=(",", ":")),
                encoding="utf-8",
            )
            manifest.append(
                {
                    "sheet": name,
                    "file": filename,
                    "rows": len(records),
                    "description": DESCRIPTIONS_EN.get(name, dictionary.get(name, "")),
                }
            )
            print(f"{name:32s} {len(records):5d} rows -> {filename}")

    manifest.append(
        {
            "sheet": "__exclus__",
            "file": None,
            "rows": 0,
            "description": "; ".join(f"{k} ({v})" for k, v in EXCLUDED_EN.items()),
        }
    )
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"\nExport complete: {len(manifest) - 1} sheets in {OUT}")


if __name__ == "__main__":
    main()
