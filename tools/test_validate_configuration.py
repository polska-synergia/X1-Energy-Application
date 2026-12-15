#!/usr/bin/env python3
"""Tests for tools/validate_configuration.py. Run: python3 -m pytest tools/ or python3 tools/test_validate_configuration.py"""
import copy
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validate_configuration import validate

REFERENCE = json.loads(
    (pathlib.Path(__file__).resolve().parent.parent / "data" / "configurations" / "reference.json")
    .read_text(encoding="utf-8"))


def test_reference_is_valid():
    assert validate(copy.deepcopy(REFERENCE)) == []


def test_wrong_totals_fail():
    config = copy.deepcopy(REFERENCE)
    config["totals"]["capacity_kwh"] = 5000
    assert any("capacity_kwh" in e for e in validate(config))


def test_soc_slicing_must_sum_to_100():
    config = copy.deepcopy(REFERENCE)
    config["node"]["lfp_core"]["soc_slicing"]["market_percent"] = 40
    assert any("SoC slicing" in e for e in validate(config))


def test_rec_cec_floor_required():
    config = copy.deepcopy(REFERENCE)
    config["ems_profiles"]["energy_community_rec_cec"]["self_consumption_floor_percent"] = 60
    assert any("70%" in e for e in validate(config))


def test_unknown_profile_fails():
    config = copy.deepcopy(REFERENCE)
    config["ems_profile"] = "unknown"
    assert any("ems_profile" in e for e in validate(config))


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
