# Fire Evacuation System - Project Report

## 1. Introduction
The Fire Evacuation System aims to minimize casualties during fire emergencies by intelligently routing occupants away from hazardous zones. Traditional fire alarms only alert occupants but do not provide safe routing. This system addresses that gap using IoT and pathfinding algorithms.

## 2. System Architecture
The architecture comprises three main layers:
1. **Perception Layer (Hardware):** ESP32 microcontrollers attached to temperature, smoke, and flame sensors. They publish telemetry via MQTT.
2. **Processing Layer (Algorithm & MQTT):** A central server aggregates the data. A sensor fusion algorithm calculates a hazard score: `Score = 0.5 * Temp + 0.3 * Smoke + 0.2 * Flame`. If the score exceeds 60, the zone is marked dangerous.
3. **Application Layer (Dashboard & Master Node):** The A* algorithm computes the safest path. Guidance is sent back to Master Nodes which display directions (Left, Right, Straight, Stop) using LEDs.

## 3. Implementation Details
- **Firmware:** The `sensor_node.ino` handles data collection. `master_node.ino` receives guidance commands and drives physical indicators.
- **Pathfinding:** The `astar.py` algorithm dynamically avoids blocked or highly hazardous grid coordinates in the building layout.
- **Simulation:** A simulated environment (`building.py`, `occupancy.py`) tests the system's efficiency with varying occupant densities.

## 4. Conclusion
The integration of IoT sensors, MQTT for lightweight communication, and dynamic pathfinding results in a robust evacuation system. Future improvements could include integrating AI-based fire prediction and a mobile application for personalized routing.
