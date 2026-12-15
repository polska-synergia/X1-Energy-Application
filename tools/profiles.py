"""Synthetic hourly PV and demand profiles for the X1 Energy simulator.

Profiles are deterministic (seeded) and clearly synthetic: they exist so the
simulation can run before pilot data is available. Real hourly data can be
supplied as CSV instead (see simulate_vpp.py --profile-csv).
"""
import math
import random


def pv_profile(capacity_mwp: float, hours: int = 8760, seed: int = 42) -> list[float]:
    """Hourly PV output in kW: seasonal daylight bell with weather noise."""
    rng = random.Random(seed)
    peak_kw = capacity_mwp * 1000
    out = []
    for h in range(hours):
        day = h // 24
        hour = h % 24
        # Seasonal daylight length and peak (northern hemisphere, ~52N).
        season = math.cos((day - 172) / 365 * 2 * math.pi)  # max at summer solstice
        day_length = 12 + 4.5 * season
        sunrise = 12 - day_length / 2
        if sunrise <= hour < sunrise + day_length:
            frac = (hour - sunrise) / day_length
            shape = math.sin(frac * math.pi) ** 1.4
            seasonal_peak = 0.55 + 0.45 * (season + 1) / 2
            weather = rng.uniform(0.45, 1.0)
            out.append(peak_kw * shape * seasonal_peak * weather)
        else:
            out.append(0.0)
    return out


def demand_profile(profile: str, nodes: int, hours: int = 8760, seed: int = 7) -> list[float]:
    """Hourly demand in kW, scaled with the number of Dual-Core nodes."""
    rng = random.Random(seed)
    base_per_node = 28.0 if profile == "industrial_ci" else 19.0
    base = base_per_node * nodes
    out = []
    for h in range(hours):
        day = h // 24
        hour = h % 24
        weekend = (day % 7) >= 5
        if profile == "industrial_ci":
            shape = 1.0 if 6 <= hour < 22 else 0.45
            if weekend:
                shape *= 0.55
        else:  # energy community: morning/evening peaks
            shape = 0.45
            if 6 <= hour < 9:
                shape = 0.95
            elif 17 <= hour < 22:
                shape = 1.15
            elif 9 <= hour < 17:
                shape = 0.65
            if weekend:
                shape *= 0.9
        season = 1 + 0.18 * math.cos((day - 15) / 365 * 2 * math.pi)  # winter higher
        out.append(base * shape * season * rng.uniform(0.9, 1.1))
    return out
