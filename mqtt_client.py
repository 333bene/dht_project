import paho.mqtt.client as mqtt
import json
from setup_db import insert_data_to_sqlite  
import sqlite3
from datetime import datetime

BROKER = "192.168.0.11"
PORT = 1883
TOPIC = "esp32/dht11/data"  

def on_connect(client, userdata, flags, rc):
    print(f"Connected to MQTT broker with result code {rc}")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())  
        print(f"Received data: {payload}")
        temperature = payload['temperature']
        humidity = payload['humidity']

        insert_data_to_sqlite(temperature, humidity) 

    except Exception as e:
        print(f"Error processing message: {e}")


def insert_data_to_sqlite(temp, humidity):
    conn = sqlite3.connect('sensor_data.db')
    cursor = conn.cursor()

    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')  

    print(f"Generated Timestamp: {timestamp}")

    cursor.execute("INSERT INTO sensor_data (timestamp, temperature, humidity) VALUES (?, ?, ?)",
                   (timestamp, temp, humidity))
    conn.commit()
    conn.close()
    print(f"Data inserted: Temperature={temp}, Humidity={humidity}, Timestamp={timestamp}")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

client.loop_forever()