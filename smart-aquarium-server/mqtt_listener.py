import paho.mqtt.client as mqtt
import requests
import json

BROKER = "localhost"
TOPIC = "aquarium/data"
WEB_API_URL = "https://aquascape.onrender.com/sensor_data"

def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        data = json.loads(payload)

        print("📩 Data diterima:", data)

        response = requests.post(WEB_API_URL, json=data)
        print("🌐 API Response:", response.status_code, response.text)

    except Exception as e:
        print("⚠️ ERROR:", e)

client = mqtt.Client()
client.connect(BROKER, 1883, 60)
client.subscribe(TOPIC)
client.on_message = on_message

print("🚀 Listening MQTT & pushing to API...")
client.loop_forever()