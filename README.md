<div align="center">
  <h1>IoT Fire Evacuation System</h1>
  <p><strong>Intelligent, real-time hazard monitoring and dynamic pathfinding for life safety.</strong></p>
</div>

## Overview

The **Fire Evacuation System** is an advanced IoT-based safety solution engineered to minimize casualties during fire emergencies. Unlike traditional fire alarms that simply trigger sirens, this system continuously gathers real-time environmental data, calculates localized hazard scores, and computes the safest, most efficient escape routes using the A* pathfinding algorithm. The computed safe routes are dynamically visually communicated to occupants via physical LED matrices/indicators at strategic locations.

---

## Key Features

- **Real-Time Sensor Fusion:** Combines data from temperature, smoke, and flame sensors to calculate a precise "Hazard Score" for every zone in a building.
- **Dynamic A* Pathfinding:** Continuously recalculates the optimal escape route in real-time as hazards spread and block traditional exits.
- **Fail-Safe Design:** Master guidance nodes fall back to a predefined red-alert state if network communication is lost.
- **Interactive Dashboard:** A live, Streamlit-based web dashboard to visualize building occupancy, hazard heatmaps, and active evacuation routes.
- **Lightweight Communication:** Employs the MQTT protocol for lightning-fast, reliable telemetry and command distribution.

---

## System Architecture

The project follows a decoupled, three-tier architecture ensuring scalability and rapid response times.

```mermaid
graph TD
    subgraph "Perception Layer (Edge Hardware)"
        S1[Sensor Node A <br/> ESP32 + Temp/Smoke]
        S2[Sensor Node B <br/> ESP32 + Temp/Smoke]
    end

    subgraph "Communication Layer"
        Broker((MQTT Broker <br/> Mosquitto))
    end

    subgraph "Processing Layer (Backend Server)"
        SF[Sensor Fusion Engine <br/> Calculates Hazard Score]
        Path[A* Pathfinding <br/> Computes Safe Routes]
    end

    subgraph "Application Layer (End-User)"
        Dash[Streamlit Dashboard <br/> Live Visualization]
        M1[Master Node <br/> LED Guidance & Buzzer]
    end

    S1 -- "Publish Telemetry" --> Broker
    S2 -- "Publish Telemetry" --> Broker
    Broker -- "Subscribe Data" --> SF
    SF -- "Update Hazard Map" --> Path
    Path -- "Publish Guidance Command" --> Broker
    Broker -- "Subscribe Guidance" --> M1
    SF -. "Update Heatmap" .-> Dash
    Path -. "Update Routes" .-> Dash
```

---

## Logic Flow & Algorithms

### Sensor Fusion & Routing Flow
When an anomaly is detected, the central algorithm aggregates the data and uses a weighted scoring mechanism: `Hazard Score = (0.5 * Temp) + (0.3 * Smoke) + (0.2 * Flame)`. If a grid coordinate exceeds the safety threshold, the node is "blocked," and the A* algorithm routes traffic around it.

```mermaid
flowchart TD
    A[Start] --> B[Receive Telemetry from Nodes]
    B --> C{Calculate Hazard Score}
    C -->|Score <= 60| D[Mark Zone as Safe]
    C -->|Score > 60| E[Mark Zone as Hazardous]
    E --> F[Update Central Hazard Grid]
    F --> G[Run A* Pathfinding Algorithm<br/>Avoid Blocked Zones]
    G --> H[Generate Directional Commands:<br/>LEFT, RIGHT, STRAIGHT, STOP]
    H --> I[Publish Command to Master Node]
    I --> A
```

---

## Repository Structure

```text
├── algorithm/
│   ├── astar.py              # A* pathfinding implementation
│   └── sensor_fusion.py      # Hazard score logic
├── dashboard/
│   └── app.py                # Streamlit web UI
├── firmware/
│   ├── master_node.ino       # ESP32 code for the visual guidance indicator
│   └── sensor_node.ino       # ESP32 code for telemetry collection
├── mqtt/
│   └── hazard_map.py         # Grid mapping and MQTT state management
├── simulation/
│   ├── building.py           # Virtual building layout models
│   ├── occupancy.py          # Occupant density simulation
│   └── simulator.py          # Master simulation runner
├── report/
│   └── report.md             # Detailed technical project report
└── README.md
```

---

## Hardware Requirements

- **Microcontrollers:** ESP32 (or ESP8266) Development Boards
- **Sensors:** 
  - MQ-2 (Smoke/Gas Sensor)
  - DHT11 / DHT22 (Temperature & Humidity Sensor)
  - IR Flame Sensor
- **Output:** 
  - Red, Yellow, Blue, Green LEDs (for directional guidance)
  - Piezo Buzzer (for audible alerts)
- **Power:** 5V Power Supply / Battery Packs

---

## Software Requirements

- [Arduino IDE](https://www.arduino.cc/en/software) or [VS Code + PlatformIO](https://platformio.org/)
- **Arduino Libraries:** `WiFi`, `PubSubClient`, `ArduinoJson`
- [Python 3.10+](https://www.python.org/)
- **Python Libraries:** `paho-mqtt`, `streamlit`
- **MQTT Broker:** [Eclipse Mosquitto](https://mosquitto.org/) (Running locally or hosted)

---

## Installation & Setup

### 1. Hardware Firmware Setup
1. Open the `.ino` files inside the `firmware/` directory using your Arduino IDE or VS Code.
2. Update the Wi-Fi credentials and the MQTT Broker IP address in both scripts:
   ```cpp
   const char* ssid = "YOUR_WIFI_SSID";
   const char* password = "YOUR_WIFI_PASSWORD";
   const char* mqttServer = "YOUR_PC_IP_ADDRESS";
   ```
3. Flash `sensor_node.ino` to your sensor-equipped ESP32 boards.
4. Flash `master_node.ino` to the ESP32 board handling the LED/buzzer outputs.

### 2. Backend & Dashboard Setup
1. Clone this repository to your local machine.
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install the required Python dependencies:
   ```bash
   pip install paho-mqtt streamlit
   ```

### 3. MQTT Broker Setup
Ensure you have an MQTT broker (like Mosquitto) running on the same network. By default, the system looks for the broker on port `1883`.

---

## Usage

1. **Start the Broker:** Launch your Mosquitto MQTT broker.
2. **Power the Nodes:** Connect your ESP32 hardware to power. They will auto-connect to the Wi-Fi and begin transmitting.
3. **Run the Dashboard:** Start the Streamlit server to monitor the live data:
   ```bash
   streamlit run dashboard/app.py
   ```
4. **Simulation (Optional):** If you don't have physical hardware running, you can run the simulator to generate mock data:
   ```bash
   python simulation/simulator.py
   ```

---

## Future Enhancements

- **Machine Learning Integration:** Implement predictive AI models to forecast fire spread trajectories based on structural data.
- **Mobile Application:** A companion app for occupants to receive personalized, GPS-assisted routing directly on their smartphones.
- **Building Management System (BMS) Hooks:** Automatic unlocking of electronic doors and shutdown of HVAC systems upon fire detection.
