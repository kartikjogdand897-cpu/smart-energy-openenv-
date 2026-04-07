"""Medium-demand task preset."""

from env import TaskConfig


def get_task_config() -> TaskConfig:
    return TaskConfig(
        name="medium",
        base_demand=5.0,
        demand_variation=2.0,
        solar_peak=5.5,
        battery_capacity=10.0,
        initial_battery=7.0,
        max_steps=24,
    )
