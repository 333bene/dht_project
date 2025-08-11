import sqlite3

# Function to create the table if it doesn't exist
def create_table():
    conn = sqlite3.connect("sensor_data.db")  
    
    conn.execute('''
    CREATE TABLE IF NOT EXISTS sensor_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        temperature REAL NOT NULL,
        humidity REAL NOT NULL
    );
    ''')

    conn.commit()
    conn.close()
    print("Database and table created successfully!")

# Function to insert data into the sensor_data table
def insert_data_to_sqlite(temp, humidity):
    conn = sqlite3.connect('sensor_data.db')
    cursor = conn.cursor()

    # Insert the data (you can add a real timestamp if needed)
    cursor.execute("INSERT INTO sensor_data (timestamp, temperature, humidity) VALUES (?, ?, ?)",
                   ("2023-08-07 12:45:30", temp, humidity))  # Example timestamp
    conn.commit()
    conn.close()
    print(f"Data inserted: Temperature={temp}, Humidity={humidity}")