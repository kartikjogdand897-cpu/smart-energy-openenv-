"""Reward calculation for Smart Energy OpenEnv."""

from __future__ import annotations


def calculate_reward(
    energy_demand: float,
    total_supplied: float,
    solar_used: float,
    battery_used: float,
    grid_used: float,
    unmet_demand: float,
) -> float:
    """
    Score an action based on service reliability and source preference.

    Priorities:
    - meet demand
    - favor solar, then battery
    - avoid grid consumption when possible
    """

    demand_met_ratio = min(total_supplied / max(energy_demand, 1e-6), 1.0)
    renewable_ratio = (solar_used + battery_used) / max(energy_demand, 1e-6)
    grid_ratio = grid_used / max(energy_demand, 1e-6)
    unmet_ratio = unmet_demand / max(energy_demand, 1e-6)

    reward = 0.0
    reward += demand_met_ratio * 10.0
    reward += solar_used * 2.0
    reward += battery_used * 1.0
    reward += renewable_ratio * 4.0
    reward -= grid_used * 2.5
    reward -= grid_ratio * 4.0
    reward -= unmet_ratio * 12.0

    return round(reward, 3)
