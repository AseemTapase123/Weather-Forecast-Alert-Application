import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

# --- 1. SETUP FOLDERS ---
if not os.path.exists('reports'):
    os.makedirs('reports')

REPORT_FILE = "reports/weather_history.csv"

# --- 2. THE SAVING LOGIC ---
def save_to_csv(city, temp, humidity, condition):
    new_data = {
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "City": city,
        "Temperature": temp,
        "Humidity": humidity,
        "Condition": condition
    }
    df = pd.DataFrame([new_data])
    # If file doesn't exist, write with header; else, append without header
    if not os.path.isfile(REPORT_FILE):
        df.to_csv(REPORT_FILE, index=False)
    else:
        df.to_csv(REPORT_FILE, mode='a', header=False, index=False)

# --- 3. UI LAYOUT ---
st.title(f"🌤️ Weather Monitor: Pune")

# Simulation Data (Replace this with your API fetch logic later)
current_temp = 38
current_humidity = 75
current_wind = 12
current_condition = "Heavy Rain"

col1, col2, col3, col4 = st.columns(4)
col1.metric("Temperature", f"{current_temp}°C")
col2.metric("Humidity", f"{current_humidity}%")
col3.metric("Wind Speed", f"{current_wind} km/h")
col4.metric("Condition", current_condition)

# --- THE TRIGGER BUTTON ---
st.markdown("### ⚙️ Actions")
if st.button("📥 Save Current Weather to Report"):
    save_to_csv("Pune", current_temp, current_humidity, current_condition)
    st.success("Data logged successfully to reports/weather_history.csv!")

st.divider()

# --- 4. THE HISTORY CHART (The part that was showing the error) ---
st.subheader("📈 Real-Time Weather History")

if os.path.exists(REPORT_FILE):
    history_df = pd.read_csv(REPORT_FILE)
    
    if not history_df.empty:
        fig = px.line(history_df, x='Timestamp', y='Temperature', 
                     title="Temperature History Log", markers=True)
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(history_df) # Show the table too
    else:
        st.warning("The report file is empty. Click the 'Save' button above!")
else:
    st.error("No report file found yet. Click the 'Save' button to create it!")