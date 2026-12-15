#!/usr/bin/env python3
"""Regenerate data/parameters.csv from data/parameters.json.

The JSON file mirrors the core parameter table in docs/parameters.md,
which remains the source of truth for the X1 Energy reference model.
Run from the repository root:

    python3 tools/export_parameters.py
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "data" / "parameters.json"
CSV_PATH = ROOT / "data" / "parameters.csv"


def main() -> int:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    rows = data["parameters"] + data.get("derived_parameters", [])

    # Basic consistency checks against the reference model.
    by_name = {row["parameter"]: row["value"] for row in data["parameters"]}
    assert by_name["bess_nodes"] * by_name["node_capacity"] == 5340, "node capacity mismatch"
    assert abs(by_name["bess_capacity"] * 1000 - 5340) < 1e-9, "BESS capacity mismatch"

    with CSV_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["parameter", "symbol", "value", "unit", "notes"])
        for row in rows:
            writer.writerow([
                row["parameter"],
                row.get("symbol") or "",
                row["value"],
                row.get("unit") or "",
                row.get("notes", ""),
            ])
    print(f"Wrote {CSV_PATH} ({len(rows)} parameters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
