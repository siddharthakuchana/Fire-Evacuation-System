# Fire Evacuation System

## Overview
The Fire Evacuation System is an IoT-based safety solution designed to provide real-time hazard monitoring and dynamic evacuation guidance. Using ESP32-based sensor nodes to collect environmental data (temperature, smoke, flame), the system evaluates hazard levels and computes optimal escape routes using the A* pathfinding algorithm.

## Project Structure
- `firmware/`: Contains Arduino (ESP32) code for the sensor nodes and master guidance node.
- `algorithm/`: Contains the core logic for sensor fusion and pathfinding (A* algorithm).
- `mqtt/`: Handles MQTT communication between nodes and the central server, maintaining the hazard map.
- `simulation/`: Simulation tools to model building occupancy and evaluate evacuation efficiency.
- `dashboard/`: A Streamlit dashboard for real-time visualization of building status and hazard maps.
- `report/`: Contains the detailed project report.

## Setup and Installation
1. Install Python 3.10+ and set up the virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install paho-mqtt streamlit
   ```
2. Configure the hardware nodes in `firmware/` by updating the Wi-Fi and MQTT broker IP settings.
3. Start your local MQTT broker (e.g., Mosquitto).
4. Run the main system or dashboard (e.g., `streamlit run dashboard/app.py`).

## Features
- **Real-Time Sensor Fusion:** Calculates hazard scores dynamically based on temperature, smoke, and flame inputs.
- **Dynamic Routing:** Recalculates safe paths in real-time as hazards spread.
- **Interactive Dashboard:** Live visualization of building status.
