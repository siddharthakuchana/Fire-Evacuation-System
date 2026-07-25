import os
import sys
import json

import paho.mqtt.client as mqtt

# Add the parent directory to sys.path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithm.sensor_fusion import hazard_score
from algorithm.astar import astar
from simulation.building import grid, start, goal
from mqtt.hazard_map import hazards, node_to_grid

def on_message(client, userdata, msg):

    data = json.loads(msg.payload.decode())

    score = hazard_score(
        data["temperature"],
        data["smoke"],
        data["flame"] * 100
    )
    
    node = data["node"]
    hazards[node] = score

    print("----------------")
    print(data)
    print(f"Hazard ({node}):", score)
    
    # Dynamic Blocking Logic
    if score > 60:
        if node in node_to_grid:
            r, c = node_to_grid[node]
            print(f"CRITICAL: {node} is dangerous! Blocking route at ({r}, {c})")
            grid[r][c] = 1
            
            # Immediately rerun A*
            path = astar(grid, start, goal)
            print("New Safe Route:", path)

client = mqtt.Client()

client.on_message = on_message

client.connect("localhost", 1883)

client.subscribe("fire/sensor")

print("Master Controller Subscribed to 'fire/sensor'. Waiting for data...")
client.loop_forever()
