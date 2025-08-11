import sqlite3
from datetime import datetime, timedelta

def update_timestamps():
    conn = sqlite3.connect('sensor_data.db')
    cursor = conn.cursor()

    current_timestamp = datetime.now()

    cursor.execute("SELECT id FROM sensor_data")
    rows = cursor.fetchall()

    for i, row in enumerate(rows):
        row_id = row[0]

        timestamp = current_timestamp - timedelta(minutes=i)
        timestamp_str = timestamp.strftime('%Y-%m-%d %H:%M:%S')

        cursor.execute("UPDATE sensor_data SET timestamp = ? WHERE id = ?", (timestamp_str, row_id))
    
    conn.commit()
    conn.close()

    print("Timestamps updated successfully with unique times.")

update_timestamps()
