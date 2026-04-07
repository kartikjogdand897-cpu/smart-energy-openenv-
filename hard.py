"""High-demand and high-randomness task preset."""

from env import TaskConfig


def get_task_config() -> TaskConfig:
    return TaskConfig(
        name="hard",
        base_demand=7.5,
        demand_variation=3.5,
        solar_peak=6.0,
        battery_capacity=12.0,
        initial_battery=8.0,
        max_steps=24,
    )
