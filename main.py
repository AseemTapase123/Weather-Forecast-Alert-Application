import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import random
import os

# Create images folder if it doesn't exist
if not os.path.exists('images'):
    os.makedirs('images')

def get_simulated_weather(city):
    print(f"--- Simulating Weather Data for: {city} ---")
    
    # Create 5 days of dummy data
    dates = [(datetime.now() + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(5)]
    temperatures = [random.randint(25, 42) for _ in range(5)] # Range typical for India
    
    data = {
        'Date': dates,
        'Temperature (°C)': temperatures,
        'Condition': random.choices(['Sunny', 'Cloudy', 'Heatwave'], k=5)
    }
    return pd.DataFrame(data)

def plot_weather(df, city):
    plt.figure(figsize=(10, 5))
    plt.plot(df['Date'], df['Temperature (°C)'], marker='o', color='orange', linewidth=2)
    
    # Alert Line (e.g., Heatwave alert at 38°C)
    plt.axhline(y=38, color='red', linestyle='--', label='Heatwave Alert (38°C)')
    
    plt.title(f"5-Day Weather Forecast Trend: {city}")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Save the visual proof
    plt.savefig('images/weather_trend.png')
    print("✅ Graph saved in images/weather_trend.png")
    plt.show()

def check_alerts(df):
    for index, row in df.iterrows():
        if row['Temperature (°C)'] > 38:
            print(f"⚠️ ALERT: Extreme heat detected on {row['Date']} ({row['Temperature (°C)']}°C)!")

if __name__ == "__main__":
    city_name = input("Enter city name: ")
    weather_df = get_simulated_weather(city_name)
    
    print("\nForecast Data:")
    print(weather_df)
    
    check_alerts(weather_df)
    plot_weather(weather_df, city_name)