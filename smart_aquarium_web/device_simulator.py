import paho.mqtt.client as mqtt
import json
import time
import random

BROKER = "localhost"
DATA_TOPIC = "aquarium/data"
COMMAND_TOPIC = "aquarium/command/feed"

client = mqtt.Client()

def on_message(client, userdata, msg):
    print("📥 COMMAND RECEIVED:", msg.payload.decode())

client.on_message = on_message
client.connect(BROKER, 1883, 60)
client.subscribe(COMMAND_TOPIC)
client.loop_start()

print("🐟 Device started. Publishing sensor data...")

while True:
    data = {
        "aquarium_id": 1,
        "temperature_c": round(random.uniform(25, 30), 2),
        "ph": round(random.uniform(6.5, 8.0), 2),
        "distance": random.randint(5, 20)
    }

    client.publish(DATA_TOPIC, json.dumps(data))
    print("📤 Published:", data)
    time.sleep(5)