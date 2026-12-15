#!/usr/bin/env python3
"""Export modular configuration presets to CSV.

Reads every preset in data/configurations/*.json, validates it with
validate_configuration.validate(), and writes data/configurations.csv
with one row per preset. Run from the repository root:

    python3 tools/export_configurations_csv.py
"""
import csv
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validate_configuration import validate

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "data" / "configurations"
CSV_PATH = ROOT / "data" / "configurations.csv"

FIELDS = [
    "configuration", "ems_profile", "nodes", "pv_capacity_mwp",
    "node_power_kw", "node_capacity_kwh",
    "lfp_power_kw", "lfp_capacity_kwh",
    "lto_power_kw", "lto_capacity_kwh",
    "total_capacity_kwh", "self_consumption_percent",
    "self_consumption_floor_percent", "status",
]


def row_for(config: dict) -> dict:
    totals = config["totals"]
    assumptions = config.get("assumptions", {})
    return {
        "configuration": config["configuration"],
        "ems_profile": config["ems_profile"],
        "nodes": config["nodes"],
        "pv_capacity_mwp": config["pv"]["capacity_mwp"],
        "node_power_kw": config["node"]["rated_power_kw"],
        "node_capacity_kwh": config["node"]["capacity_kwh"],
        "lfp_power_kw": totals["lfp_power_kw"],
        "lfp_capacity_kwh": totals["lfp_capacity_kwh"],
        "lto_power_kw": totals["lto_power_kw"],
        "lto_capacity_kwh": totals["lto_capacity_kwh"],
        "total_capacity_kwh": totals["capacity_kwh"],
        "self_consumption_percent": assumptions.get("self_consumption_percent", ""),
        "self_consumption_floor_percent": assumptions.get("self_consumption_floor_percent", ""),
        "status": config["status"],
    }


def main() -> int:
    paths = sorted(CONFIG_DIR.glob("*.json"))
    if not paths:
        print("No configuration presets found.", file=sys.stderr)
        return 1
    rows = []
    for path in paths:
        config = json.loads(path.read_text(encoding="utf-8"))
        errors = validate(config)
        if errors:
            print(f"FAIL {path}: " + "; ".join(errors), file=sys.stderr)
            return 1
        rows.append(row_for(config))
    rows.sort(key=lambda r: r["nodes"])
    with CSV_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {CSV_PATH} ({len(rows)} configurations)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
