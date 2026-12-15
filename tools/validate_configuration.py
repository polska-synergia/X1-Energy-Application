#!/usr/bin/env python3
"""Validate X1 Energy modular configuration presets.

Checks the consistency rules documented in docs/modular-configuration.md:
node arithmetic, totals, SoC slicing and EMS profile priorities.

Usage (from the repository root):
    python3 tools/validate_configuration.py [path ...]

Without arguments it validates every JSON file in data/configurations/.
Exit code 0 means all configurations are valid.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_DIR = ROOT / "data" / "configurations"

NODE = {
    "rated_power_kw": 135,
    "capacity_kwh": 267,
    "lfp_power_kw": 135,
    "lfp_capacity_kwh": 261,
    "lto_power_kw": 6,
    "lto_capacity_kwh": 6,
}
PROFILES = {"industrial_ci", "energy_community_rec_cec"}


def validate(config: dict) -> list[str]:
    errors: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    check(bool(config.get("configuration")), "missing 'configuration' name")
    check("pilot" in str(config.get("status", "")).lower(),
          "status must state that the model requires pilot validation")
    check(bool(config.get("canonical_source")), "missing 'canonical_source'")
    check(config.get("node_type") == "x1-energy-dual-core-lto-lfp-cloud-vpp",
          "node_type must be the Dual-Core platform")
    check(config.get("ems_profile") in PROFILES,
          f"ems_profile must be one of {sorted(PROFILES)}")

    nodes = config.get("nodes")
    check(isinstance(nodes, int) and nodes > 0, "nodes must be a positive integer")
    if not isinstance(nodes, int):
        return errors

    node = config.get("node", {})
    lfp = node.get("lfp_core", {})
    lto = node.get("lto_buffer", {})
    check(node.get("rated_power_kw") == NODE["rated_power_kw"], "node rated_power_kw must be 135")
    check(node.get("capacity_kwh") == NODE["capacity_kwh"], "node capacity_kwh must be 267")
    check(lfp.get("power_kw") == NODE["lfp_power_kw"], "LFP core power_kw must be 135")
    check(lfp.get("capacity_kwh") == NODE["lfp_capacity_kwh"], "LFP core capacity_kwh must be 261")
    check(lto.get("power_kw") == NODE["lto_power_kw"], "LTO buffer power_kw must be 6")
    check(lto.get("capacity_kwh") == NODE["lto_capacity_kwh"], "LTO buffer capacity_kwh must be 6")
    check(lfp.get("capacity_kwh", 0) + lto.get("capacity_kwh", 0) == node.get("capacity_kwh"),
          "LFP + LTO capacity must equal node capacity")

    totals = config.get("totals", {})
    check(totals.get("lfp_capacity_kwh") == nodes * NODE["lfp_capacity_kwh"],
          "totals.lfp_capacity_kwh must equal nodes x 261")
    check(totals.get("lto_capacity_kwh") == nodes * NODE["lto_capacity_kwh"],
          "totals.lto_capacity_kwh must equal nodes x 6")
    check(totals.get("capacity_kwh") == nodes * NODE["capacity_kwh"],
          "totals.capacity_kwh must equal nodes x 267")
    check(totals.get("lfp_power_kw") == nodes * NODE["lfp_power_kw"],
          "totals.lfp_power_kw must equal nodes x 135")
    check(totals.get("lto_power_kw") == nodes * NODE["lto_power_kw"],
          "totals.lto_power_kw must equal nodes x 6")

    slicing = lfp.get("soc_slicing", {})
    percents = [slicing.get(k) for k in
                ("emergency_percent", "grid_services_percent", "market_percent")]
    if all(isinstance(p, (int, float)) for p in percents):
        check(abs(sum(percents) - 100) < 1e-9, "SoC slicing percents must sum to 100")

    profiles = config.get("ems_profiles", {})
    rec = profiles.get("energy_community_rec_cec", {})
    check(rec.get("self_consumption_floor_percent", 0) >= 70,
          "REC/CEC profile must declare a self-consumption floor of at least 70%")
    check(bool(rec.get("residual_flexibility")),
          "REC/CEC profile must declare residual flexible capacity")
    ci = profiles.get("industrial_ci", {})
    ci_slicing = ci.get("soc_slicing_percent") or {}
    if ci_slicing:
        check(abs(sum(ci_slicing.values()) - 100) < 1e-9,
              "industrial C&I SoC slicing percents must sum to 100")

    if config.get("configuration") == "reference":
        check(nodes == 20, "reference preset must have 20 nodes")
        check(config.get("pv", {}).get("capacity_mwp") == 1.37,
              "reference preset PV capacity must be 1.37 MWp")
        check(config.get("assumptions", {}).get("self_consumption_percent") == 71,
              "reference preset self-consumption assumption must be 71%")

    return errors


def main(argv: list[str]) -> int:
    paths = [pathlib.Path(a) for a in argv] or sorted(DEFAULT_DIR.glob("*.json"))
    if not paths:
        print("No configuration files found.", file=sys.stderr)
        return 1
    failed = False
    for path in paths:
        try:
            config = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FAIL {path}: {exc}")
            failed = True
            continue
        errors = validate(config)
        if errors:
            failed = True
            print(f"FAIL {path}:")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"OK   {path} ({config.get('configuration')}, {config.get('nodes')} nodes, {config.get('ems_profile')})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
