#!/usr/bin/env python3
"""Tests for tools/simulate_vpp.py."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from profiles import demand_profile, pv_profile
from simulate_vpp import simulate

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name):
    return json.loads((ROOT / "data" / "configurations" / f"{name}.json").read_text(encoding="utf-8"))


def run(name, hours=8760):
    config = load(name)
    pv = pv_profile(config["pv"]["capacity_mwp"], hours)
    demand = demand_profile(config["ems_profile"], config["nodes"], hours)
    return simulate(config, pv, demand)


def test_soc_stays_in_range():
    result = run("reference", hours=720)
    capacity = 5220
    for row in result["rows"]:
        assert 0.10 * capacity - 1 <= row["soc_kwh"] <= 0.95 * capacity + 1


def test_industrial_emergency_layer_untouched():
    result = run("reference", hours=8760)
    assert min(r["soc_percent"] for r in result["rows"]) >= 20 - 0.1


def test_energy_balance():
    result = run("community-large", hours=720)
    s = result["summary"]
    # PV + import + discharge covers demand + export + charge (within losses/rounding).
    lhs = s["pv_energy_kwh"] + s["grid_import_kwh"] + s["discharged_kwh"]
    rhs = s["demand_energy_kwh"] + s["grid_export_kwh"] + s["charged_kwh"]
    assert abs(lhs - rhs) < 1.0


def test_self_consumption_reported():
    s = run("pilot-small", hours=8760)["summary"]
    assert 0 <= s["self_consumption_percent"] <= 100
    assert s["self_consumption_floor_percent"] == 70


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"PASS {name}")
