import json
import threading
import os
import sys

# Add parent directory to access algorithm
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import paho.mqtt.client as mqtt
from dashboard.state import sensor_data
from algorithm.sensor_fusion import hazard_score

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    
    # The publisher only sends temp, smoke, and flame, we compute hazard here
    node = data["node"]
    temp = data["temperature"]
    smoke = data["smoke"]
    flame = data["flame"]
    
    score = hazard_score(temp, smoke, flame * 100)

    if node in sensor_data:
        sensor_data[node] = {
            "temp": temp,
            "smoke": smoke,
            "hazard": score
        }

client = mqtt.Client()
client.on_message = on_message

def start_mqtt():
    try:
        client.connect("localhost", 1883)
        client.subscribe("fire/sensor")
        threading.Thread(target=client.loop_forever, daemon=True).start()
    except ConnectionRefusedError:
        print("Warning: Could not connect to MQTT broker on localhost:1883. Ensure it is running.")
    except Exception as e:
        print(f"MQTT Connection Error: {e}")
