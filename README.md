# 🌤️ Weather Forecast & Alert Application

A professional Python-based weather monitoring system that provides real-time weather analysis, automated alert generation, historical weather logging, and interactive data visualization using live APIs and virtual simulation datasets.

---

## 🚀 Features

- Real-Time Weather Monitoring
- OpenWeatherMap API Integration
- Offline Simulation Mode
- Automated Temperature & Rain Alerts
- CSV-Based Weather Logging
- Interactive Streamlit Dashboard
- Plotly Weather Visualizations

---

## 🛠️ Tech Stack

| Category | Technology |
|---|---|
| Language | Python |
| Dashboard | Streamlit |
| Data Processing | Pandas |
| Visualization | Plotly |
| API Integration | Requests |
| Environment Variables | Python-dotenv |

---

## 📸 Project Preview

### Dashboard View
![Dashboard](images/dashboard_main_view.png)

### Weather Analytics
![Analytics](images/weather_trends_analytics.png)

---

## 📂 Project Structure

```text
Weather-Forecast-Alert-Application/
│
├── data/
├── images/
├── outputs/
├── reports/
├── src/
├── app.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Install project dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
API_KEY=your_api_key_here
```

---

## ▶️ Run Application

### Streamlit Dashboard

```bash
streamlit run app.py
```

### Terminal Version

```bash
python main.py
```

---

## 🧪 Simulation Mode

The application supports virtual weather simulation for offline testing and alert validation without requiring live API access.

---

## 🚨 Supported Alerts

- High Temperature Alert
- Rain Alert
- Humidity Alert
- Storm Warning

---

## 🔒 Security

Sensitive files such as `.env` and API credentials are excluded using `.gitignore`.

---

## 📈 Future Enhancements

- Email/SMS Notifications
- AI-Based Forecast Prediction
- Database Integration
- Multi-City Monitoring

---