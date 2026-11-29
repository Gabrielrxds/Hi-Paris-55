#!/usr/bin/env python3
"""Append the French chambers (Assemblée nationale, Sénat) to the site JSON.

Run after ``export_site_data.py``. Inputs are aggregated CSVs in ``data_fr/``,
produced by the parl_v1 scripts re-run on the two French sources (same
methods, same parameters). No speech text is read or written.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FR_DIR = ROOT / "data_fr"
OUT = ROOT / "docs" / "data"
FR_SOURCES = {"assemblee", "senat"}

# site JSON  <-  French CSV
PAIRS = {
    "series_mois": "series_month.csv",
    "series_semestre": "series_semester.csv",
    "series_choix_granularite": "series_choice.csv",
    "tendances": "series_trend.csv",
    "stl_mensuel": "stl_fr.csv",
    "elections_fenetre": "elections.csv",
    "elections_placebo": "elections_placebo.csv",
    "elections_trous": "elections_gaps.csv",
    "anomalies": "anomalies_fr.csv",
    "periodicite": "periodicity.csv",
    "autocorrelation": "periodicity_acf.csv",
    "profil_saisonnier": "seasonal_profile.csv",
}


def convert(value: str):
    if value == "":
        return None
    if value in ("True", "False"):
        return value == "True"
    try:
        number = float(value)
    except ValueError:
        return value
    if math.isnan(number) or math.isinf(number):
        return None
    if number.is_integer() and abs(number) < 1e15:
        return int(number)
    return float(f"{number:.6g}")


def main() -> None:
    for name, csv_name in PAIRS.items():
        path = OUT / f"{name}.json"
        records = [r for r in json.loads(path.read_text(encoding="utf-8"))
                   if r.get("source") not in FR_SOURCES]
        with open(FR_DIR / csv_name, encoding="utf-8") as f:
            french = [{k: convert(v) for k, v in row.items()} for row in csv.DictReader(f)]
        french = [r for r in french if r.get("source") in FR_SOURCES]
        path.write_text(json.dumps(records + french, ensure_ascii=False, separators=(",", ":")),
                        encoding="utf-8")
        print(f"{name}: {len(records)} existing + {len(french)} French rows")



def update_manifest() -> None:
    """Refresh row counts and wording in the data dictionary after the merge."""
    import re
    path = OUT / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    for entry in manifest:
        file = entry.get("file")
        if not file or not (OUT / file).exists() or entry.get("sheet") == "LISEZ_MOI":
            continue
        n = len(json.loads((OUT / file).read_text(encoding="utf-8")))
        desc = entry.get("description", "")
        desc = desc.replace("by English parliament", "by chamber (UK, US, National Assembly, Senate)")
        desc = re.sub(r"\(\d[\d,]* rows\)", f"({n:,} rows)", desc)
        if entry.get("sheet") in PAIRS and "French chambers" not in desc:
            desc += " Includes the two French chambers."
        entry["description"] = desc
        entry["rows"] = n
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
    update_manifest()
