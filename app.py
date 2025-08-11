import pandas as pd
import sqlite3
import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px
from datetime import datetime

# Function to load and filter data from the SQLite database
def load_data():
    conn = sqlite3.connect('sensor_data.db')
    query = "SELECT * FROM sensor_data"
    df = pd.read_sql(query, conn)
    conn.close()

    # Convert the timestamp column to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Get today's date and filter the data for today
    today = datetime.today().date()
    df_today = df[df['timestamp'].dt.date == today]

    # Filter the data for a specific hour range (e.g., between 01:11 and 01:55)
    start_time = datetime.combine(today, datetime.min.time()) + pd.Timedelta(hours=1, minutes=11)
    end_time = datetime.combine(today, datetime.min.time()) + pd.Timedelta(hours=1, minutes=55)

    df_filtered = df_today[(df_today['timestamp'] >= start_time) & (df_today['timestamp'] <= end_time)]
    
    return df_filtered

# Function to plot a line chart of temperature and humidity over time
def plot_line_chart(df):
    st.subheader("Line Chart of Temperature and Humidity Over Time")

    # Ensure timestamp is datetime (already handled in load_data, but just in case)
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(df['timestamp'], df['temperature'], label='Temperature (°C)', color='tab:blue')
    ax.plot(df['timestamp'], df['humidity'], label='Humidity (%)', color='tab:orange')

    ax.set_xlabel('Timestamp')
    ax.set_ylabel('Value')
    ax.set_title('Temperature and Humidity Over Time')
    ax.legend(loc='upper left')
    st.pyplot(fig)

# Function to plot an interactive plot with Plotly
def plot_interactive(df):
    st.subheader("Interactive Plot of Temperature and Humidity Over Time")
    fig = px.line(df, x='timestamp', y=['temperature', 'humidity'], title="Temperature and Humidity Over Time")
    st.plotly_chart(fig)

# Function to display a bar chart (optional)
def plot_bar_chart(df):
    st.subheader("Bar Chart of Temperature and Humidity by Hour")

    # Group data by hour for aggregation
    df['hour'] = df['timestamp'].dt.hour
    hourly_data = df.groupby('hour').agg({'temperature': 'mean', 'humidity': 'mean'}).reset_index()

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(hourly_data['hour'], hourly_data['temperature'], label="Average Temperature", alpha=0.6)
    ax.bar(hourly_data['hour'], hourly_data['humidity'], label="Average Humidity", alpha=0.6)

    ax.set_xlabel('Hour of the Day')
    ax.set_ylabel('Average Value')
    ax.set_title('Average Temperature and Humidity by Hour')
    ax.legend(loc='upper left')
    st.pyplot(fig)

def main():
    st.title("DHT Sensor Data Visualization")

    df = load_data()

    if df.empty:
        st.write("No data available for the selected time period.")
    else:
       
        if st.checkbox('Show Raw Data'):
            st.write(df.tail(10))  

        chart_type = st.selectbox("Select chart type:", ["Line Chart", "Interactive Plot", "Bar Chart"])

        if chart_type == "Line Chart":
            plot_line_chart(df)
        elif chart_type == "Interactive Plot":
            plot_interactive(df)
        elif chart_type == "Bar Chart":
            plot_bar_chart(df)

if __name__ == "__main__":
    main()

