#!/usr/bin/env python3
"""Basic VPP / flexibility simulation for X1 Energy modular configurations.

Hourly energy balance for a configuration preset and its EMS profile.
No price valuation in this stage; the price source for the later arbitrage
step is TGE (Polish Power Exchange), day-ahead market (RDN) hourly prices,
supplied as CSV.

Assumptions (explicit, configurable): round-trip efficiency 90%,
SoC operating range 10-95%. Results describe the reference model with
synthetic profiles unless --profile-csv supplies real hourly data.

Usage (from the repository root):
    python3 tools/simulate_vpp.py data/configurations/reference.json
    python3 tools/simulate_vpp.py data/configurations/community-large.json --hours 8760
"""
import argparse
import csv
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from profiles import demand_profile, pv_profile
from validate_configuration import validate

ROOT = pathlib.Path(__file__).resolve().parent.parent


def simulate(config: dict, pv: list[float], demand: list[float],
             efficiency: float = 0.90, soc_min: float = 0.10, soc_max: float = 0.95) -> dict:
    totals = config["totals"]
    capacity = totals["lfp_capacity_kwh"]
    power = totals["lfp_power_kw"]
    profile = config["ems_profile"]
    # Industrial C&I: emergency layer (20% SoC) is untouchable for services.
    floor = max(soc_min, 0.20) if profile == "industrial_ci" else soc_min
    soc = 0.5 * capacity
    rows = []
    pv_total = demand_total = grid_import = grid_export = 0.0
    charged = discharged = 0.0
    peak_import = peak_demand = 0.0
    residual_capacity_hours = 0.0
    sqrt_eff = efficiency ** 0.5
    for h, (pv_kw, dem_kw) in enumerate(zip(pv, demand)):
        net = pv_kw - dem_kw
        charge = discharge = 0.0
        if net > 0:
            room = (soc_max * capacity - soc) / sqrt_eff
            charge = min(net, power, max(room, 0.0))
            soc += charge * sqrt_eff
            export = net - charge
            imp = 0.0
        else:
            available = (soc - floor * capacity) * sqrt_eff
            discharge = min(-net, power, max(available, 0.0))
            soc -= discharge / sqrt_eff
            imp = -net - discharge
            export = 0.0
        # Residual flexible capacity above the EMS floor, in kWh.
        residual = max(soc - floor * capacity, 0.0)
        residual_capacity_hours += residual
        pv_total += pv_kw; demand_total += dem_kw
        grid_import += imp; grid_export += export
        charged += charge; discharged += discharge
        peak_import = max(peak_import, imp); peak_demand = max(peak_demand, dem_kw)
        rows.append({
            "hour": h, "pv_kw": round(pv_kw, 2), "demand_kw": round(dem_kw, 2),
            "charge_kw": round(charge, 2), "discharge_kw": round(discharge, 2),
            "soc_kwh": round(soc, 2), "soc_percent": round(100 * soc / capacity, 2),
            "grid_import_kw": round(imp, 2), "grid_export_kw": round(export, 2),
            "residual_flexibility_kwh": round(residual, 2),
        })
    self_consumption = 100 * (pv_total - grid_export) / pv_total if pv_total else 0.0
    summary = {
        "configuration": config["configuration"],
        "ems_profile": profile,
        "nodes": config["nodes"],
        "hours": len(rows),
        "assumptions": {
            "round_trip_efficiency": efficiency,
            "soc_range_percent": [100 * soc_min, 100 * soc_max],
            "profiles": "synthetic unless --profile-csv supplied",
            "price_valuation": "none in this stage; future source: TGE day-ahead (RDN)",
        },
        "pv_energy_kwh": round(pv_total, 1),
        "demand_energy_kwh": round(demand_total, 1),
        "grid_import_kwh": round(grid_import, 1),
        "grid_export_kwh": round(grid_export, 1),
        "charged_kwh": round(charged, 1),
        "discharged_kwh": round(discharged, 1),
        "self_consumption_percent": round(self_consumption, 2),
        "self_consumption_floor_percent": 70 if profile == "energy_community_rec_cec" else None,
        "peak_demand_kw": round(peak_demand, 1),
        "peak_grid_import_kw": round(peak_import, 1),
        "peak_shaving_kw": round(peak_demand - peak_import, 1),
        "average_residual_flexibility_kwh": round(residual_capacity_hours / max(len(rows), 1), 1),
        "equivalent_full_cycles": round(discharged / capacity, 2) if capacity else 0,
        "status": "reference model simulation; requires pilot validation",
    }
    return {"summary": summary, "rows": rows}


def load_profile_csv(path: pathlib.Path) -> tuple[list[float], list[float]]:
    pv, demand = [], []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            pv.append(float(row["pv_kw"]))
            demand.append(float(row["demand_kw"]))
    return pv, demand


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preset", help="path to a configuration preset JSON")
    parser.add_argument("--hours", type=int, default=8760)
    parser.add_argument("--efficiency", type=float, default=0.90)
    parser.add_argument("--profile-csv", help="CSV with pv_kw,demand_kw columns")
    parser.add_argument("--out-dir", default=str(ROOT / "data" / "simulation"))
    args = parser.parse_args()

    config = json.loads(pathlib.Path(args.preset).read_text(encoding="utf-8"))
    errors = validate(config)
    if errors:
        print("Invalid preset: " + "; ".join(errors), file=sys.stderr)
        return 1
    if args.profile_csv:
        pv, demand = load_profile_csv(pathlib.Path(args.profile_csv))
        pv, demand = pv[:args.hours], demand[:args.hours]
    else:
        pv = pv_profile(config["pv"]["capacity_mwp"], args.hours)
        demand = demand_profile(config["ems_profile"], config["nodes"], args.hours)

    result = simulate(config, pv, demand, efficiency=args.efficiency)
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    name = config["configuration"]
    (out_dir / f"{name}-summary.json").write_text(
        json.dumps(result["summary"], indent=2) + "\n", encoding="utf-8")
    with (out_dir / f"{name}-timeseries.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(result["rows"][0].keys()))
        writer.writeheader(); writer.writerows(result["rows"])
    print(json.dumps(result["summary"], indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
