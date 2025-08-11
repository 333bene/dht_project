import paho.mqtt.client as mqtt
import sqlite3
import json

BROKER = "192.168.0.11"
PORT = 1883
TOPIC = "esp32/dht11/data"  

def insert_data_to_sqlite(temp, humidity):
    conn = sqlite3.connect('sensor_data.db')
    cursor = conn.cursor()
    
    cursor.execute("INSERT INTO sensor_data (timestamp, temperature, humidity) VALUES (?, ?, ?)",
                   ("2023-08-07 12:45:30", temp, humidity)) 
    conn.commit()
    conn.close()
    print(f"Data inserted: Temperature={temp}, Humidity={humidity}")

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())  
    temperature = payload['temperature']
    humidity = payload['humidity']
    
    insert_data_to_sqlite(temperature, humidity)

client = mqtt.Client()

client.on_message = on_message
client.connect(BROKER, PORT, 60)

client.subscribe(TOPIC)

client.loop_forever()