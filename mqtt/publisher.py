import json
import random
import time
import sys

import paho.mqtt.client as mqtt

broker = "localhost"   # Replace with Raspberry Pi IP if needed
topic = "fire/sensor"

# Default to Node_A, but allow passing node name via terminal
node_name = sys.argv[1] if len(sys.argv) > 1 else "Node_A"

client = mqtt.Client()
client.connect(broker, 1883)

print(f"Publisher {node_name} started... Publishing to {topic}")

while True:

    data = {
        "node": node_name,
        "temperature": random.randint(20,100),
        "smoke": random.randint(0,100),
        "flame": random.randint(0,1)
    }

    client.publish(topic, json.dumps(data))

    print("Published:", data)

    time.sleep(2)
