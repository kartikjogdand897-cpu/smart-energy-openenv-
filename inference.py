"""Run a short simulation using built-in AI-style energy allocation logic."""

from __future__ import annotations

from typing import Dict

from env import SmartEnergyEnv
from reward import calculate_reward
from tasks.easy import get_task_config


def decide_action(state: Dict[str, float]) -> Dict[str, float]:
    """Simple policy that prioritizes solar, then battery, then grid."""

    demand = state["energy_demand"]
    solar_available = state["solar_available"]
    battery_level = state["battery_level"]

    solar_use = min(solar_available, demand)
    remaining = max(0.0, demand - solar_use)

    battery_reserve = 1.0
    usable_battery = max(0.0, battery_level - battery_reserve)
    battery_use = min(usable_battery, remaining)
    remaining -= battery_use

    grid_use = max(0.0, remaining)

    return {
        "solar": round(solar_use, 3),
        "battery": round(battery_use, 3),
        "grid": round(grid_use, 3),
    }


def main() -> None:
    env = SmartEnergyEnv(task_config=get_task_config(), seed=7)
    state = env.reset()

    print("Smart Energy OpenEnv Simulation")
    print("-" * 40)

    for step in range(10):
        action = decide_action(state)
        next_state, done, info = env.step(action)
        reward = calculate_reward(
            energy_demand=state["energy_demand"],
            total_supplied=info["total_supplied"],
            solar_used=info["solar_used"],
            battery_used=info["battery_used"],
            grid_used=info["grid_used"],
            unmet_demand=info["unmet_demand"],
        )

        print(f"Step {step + 1}")
        print(f"  State : {state}")
        print(f"  Action: {action}")
        print(f"  Reward: {reward}")
        print()

        state = next_state
        if done:
            break


if __name__ == "__main__":
    main()
