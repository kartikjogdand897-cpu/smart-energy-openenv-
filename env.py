"""Core simulation environment for Smart Energy OpenEnv."""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Dict, Tuple

try:
    import numpy as np
except ModuleNotFoundError:  # pragma: no cover - fallback for minimal runtime environments
    np = None


@dataclass
class TaskConfig:
    """Configuration values that shape a demand profile."""

    name: str
    base_demand: float
    demand_variation: float
    solar_peak: float
    battery_capacity: float
    initial_battery: float
    max_steps: int = 24


class SmartEnergyEnv:
    """Simulation environment for optimizing solar, battery, and grid usage."""

    def __init__(self, task_config: TaskConfig, seed: int | None = 42) -> None:
        self.task_config = task_config
        self.seed = seed
        self.rng = np.random.default_rng(seed) if np is not None else random.Random(seed)
        self.max_steps = task_config.max_steps

        self.time_step = 0
        self.energy_demand = 0.0
        self.solar_available = 0.0
        self.battery_level = min(task_config.initial_battery, task_config.battery_capacity)

    def reset(self) -> Dict[str, float]:
        """Reset the environment to an initial state."""

        self.time_step = 0
        self.battery_level = min(
            self.task_config.initial_battery,
            self.task_config.battery_capacity,
        )
        self._update_energy_state()
        return self.get_state()

    def step(self, action: Dict[str, float]) -> Tuple[Dict[str, float], bool, Dict[str, float]]:
        """
        Apply an energy allocation action.

        Action values are requested energy allocations for:
        - solar
        - battery
        - grid
        """

        requested_solar = max(0.0, float(action.get("solar", 0.0)))
        requested_battery = max(0.0, float(action.get("battery", 0.0)))
        requested_grid = max(0.0, float(action.get("grid", 0.0)))

        solar_used = min(requested_solar, self.solar_available)
        remaining_after_solar = max(0.0, self.energy_demand - solar_used)

        battery_used = min(requested_battery, self.battery_level, remaining_after_solar)
        self.battery_level -= battery_used
        remaining_after_battery = max(0.0, remaining_after_solar - battery_used)

        grid_used = min(requested_grid, remaining_after_battery)
        total_supplied = solar_used + battery_used + grid_used
        unmet_demand = max(0.0, self.energy_demand - total_supplied)

        self.time_step += 1
        done = self.time_step >= self.max_steps

        info = {
            "solar_used": solar_used,
            "battery_used": battery_used,
            "grid_used": grid_used,
            "total_supplied": total_supplied,
            "unmet_demand": unmet_demand,
        }

        if not done:
            self._update_energy_state()

        return self.get_state(), done, info

    def get_state(self) -> Dict[str, float]:
        """Return the current observable environment state."""

        return {
            "energy_demand": round(self.energy_demand, 3),
            "solar_available": round(self.solar_available, 3),
            "battery_level": round(self.battery_level, 3),
            "time_step": self.time_step,
        }

    def _update_energy_state(self) -> None:
        """Generate demand and solar availability for the current timestep."""

        phase = (self.time_step % self.max_steps) / max(1, self.max_steps - 1)

        demand_wave = self._sin(phase * math.pi * 2.0 - (math.pi / 2.0))
        demand_noise = self._uniform(
            -self.task_config.demand_variation,
            self.task_config.demand_variation,
        )
        self.energy_demand = max(
            0.1,
            self.task_config.base_demand + (demand_wave * self.task_config.demand_variation) + demand_noise,
        )

        solar_curve = self._sin(phase * math.pi)
        solar_noise = self._uniform(-0.5, 0.5)
        self.solar_available = max(
            0.0,
            (self.task_config.solar_peak * solar_curve) + solar_noise,
        )

    @staticmethod
    def _sin(value: float) -> float:
        return float(np.sin(value)) if np is not None else math.sin(value)

    def _uniform(self, low: float, high: float) -> float:
        return float(self.rng.uniform(low, high))
