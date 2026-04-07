"""Low-demand task preset."""

from env import TaskConfig


def get_task_config() -> TaskConfig:
    return TaskConfig(
        name="easy",
        base_demand=3.0,
        demand_variation=1.0,
        solar_peak=4.5,
        battery_capacity=8.0,
        initial_battery=6.0,
        max_steps=24,
    )
