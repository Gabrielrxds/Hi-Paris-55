"""Assemble compatible RankUp checkpoints from separate seed runs."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path
import pandas as pd


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", nargs="+", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    manifests = [json.loads((p / "manifest.json").read_text(encoding="utf-8")) for p in args.inputs]
    reference = dict(manifests[0])
    for field in ("features", "targets", "config", "rows", "grouped_cv", "unlabeled_path", "unlabeled_rows_used"):
        if any(m[field] != reference[field] for m in manifests[1:]):
            raise ValueError(f"Incompatible RankUp manifests: {field} differs.")
    if args.output.exists() and any(args.output.iterdir()):
        raise ValueError("Output directory is not empty; choose another destination.")
    args.output.mkdir(parents=True, exist_ok=True)
    seeds, records = [], []
    identities = set()
    for source in args.inputs:
        source_manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
        seeds.extend(source_manifest["seeds"])
        for record in json.loads((source / "models.json").read_text(encoding="utf-8")):
            identity = (record["target"], record["fold"], record["seed"])
            if identity in identities:
                raise ValueError(f"Duplicate checkpoint identity: {identity}")
            identities.add(identity)
            src = source / record["path"]
            if digest(src) != record["sha256"]:
                raise ValueError(f"Source checkpoint checksum mismatch: {src}")
            dst = args.output / record["path"]
            shutil.copy2(src, dst)
            records.append({**record, "sha256": digest(dst)})
    seeds = sorted(set(seeds))
    expected = {(t, f, s) for t in reference["targets"] for f in range(reference["grouped_cv"]) for s in seeds}
    if identities != expected:
        raise ValueError("Merged checkpoints do not cover every target/fold/seed.")
    reference["seeds"] = seeds
    (args.output / "manifest.json").write_text(json.dumps(reference, indent=2), encoding="utf-8")
    (args.output / "models.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    oof = pd.concat([pd.read_csv(p / "oof_predictions.csv") for p in args.inputs], ignore_index=True)
    oof.to_csv(args.output / "oof_predictions.csv", index=False)
    print(f"Assembled {len(records)} checkpoints, seeds={seeds}, output={args.output}")


if __name__ == "__main__":
    main()
