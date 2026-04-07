# Smart Energy OpenEnv

Smart Energy OpenEnv is a small AI-native Python simulation project for energy optimization. It models a system that must satisfy changing electricity demand by choosing among solar, battery, and grid energy, with an internal decision policy that prioritizes cleaner energy sources first.

## AI-native concept

This project is AI-native in the sense that the decision-making logic lives inside the environment workflow instead of calling an external service. The policy in `inference.py` observes the current state, reasons over available resources, and automatically selects an action using the source preference:

1. Solar first
2. Battery second
3. Grid last

The environment changes over time, so each decision reacts to:

- current energy demand
- solar availability
- battery level
- timestep progression

## Project structure

```text
Smart Energy OpenEnv/
|-- env.py
|-- reward.py
|-- inference.py
|-- openenv.yaml
|-- requirements.txt
|-- Dockerfile
|-- README.md
`-- tasks/
    |-- easy.py
    |-- medium.py
    `-- hard.py
```

## How it works

- `env.py` defines `SmartEnergyEnv` with `reset()`, `step(action)`, and `get_state()`.
- `reward.py` scores actions by rewarding demand fulfillment and renewable usage while penalizing grid dependence.
- `inference.py` runs a 10-step simulation and prints the state, chosen action, and reward.
- `tasks/` contains difficulty presets for different demand profiles.

## Run locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the simulation:

```bash
python inference.py
```

## Run with Docker

Build the image:

```bash
docker build -t smart-energy-openenv .
```

Run the container:

```bash
docker run --rm smart-energy-openenv
```
