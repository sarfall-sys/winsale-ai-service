# Python AI Microservice (Flask + Pandas + Scikit-Learn)

This service provides **AI-powered analytics** for the Sales Dashboard system.  
It receives data from the Laravel backend and returns:

- 📈 **Forecasts** (next 7 days)
- 💡 **Insights** (trends, best/worst products, peak days)
- 🚨 **Anomalies detection** (spikes, drops, fast-selling, dead stock)

This microservice runs independently on Python/Flask and communicates via HTTP.

---

## 🧰 Tech Stack
- **Python 3.10+**
- **Flask** (API server)
- **Pandas** (data processing)
- **NumPy**
- **Scikit-learn** (LinearRegression)
- **Logging**

---

## 🚀 Features

### 📈 Forecasting
Generates a 7-day forecast based on linear regression of past sales.

### 💡 Insights
- Sales trend (up, down, stable)
- Best/worst-selling products
- Low-selling product list
- Weekly pattern (peak weekday)
- Average sales health evaluation

### 🚨 Anomalies Detection
Detects:
- Spikes
- Drops
- Fast-selling bursts
- Dead stock (0 sales for last 10 days)

---
## 🛠️ Known Limitations

- Works best with enough sales data (ideally 30+ entries).

- Forecast is simple linear regression (not statistical ARIMA).

- Anomalies detection thresholds may need tuning for small dataset

---
## 🧭 Future Improvements

- Replace LinearRegression
- Use rolling averages for cleaner anomaly detection
- Store historical insights and anomalies in Laravel’s database
- Implement caching layer for repeated requests
---
📄 License
MIT License
