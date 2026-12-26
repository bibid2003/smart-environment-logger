# Smart Environment Logger & Dashboard

A Python monitoring system that simulates environmental sensors, logs readings to CSV, emails alerts when values go out of range, and shows the data on an interactive web dashboard.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python) ![Flask](https://img.shields.io/badge/Flask-3.1-green?logo=flask) ![Plotly](https://img.shields.io/badge/Plotly-6-blue?logo=plotly)

## Features

- Simulates temperature (20-45 °C), humidity (30-80 %) and motion every 5 seconds
- Logs every reading to `data/sensor_log.csv`
- Email alerts for temperature above 40 °C, humidity below 35 % or motion, with a 5-minute cooldown so alerts don't flood the inbox
- Flask dashboard with Plotly charts, date and time range filtering and CSV download

## Project structure

```
smart-environment-logger/
├── main.py                  # sensor loop: simulate, log, alert
├── dashboard.py             # Flask + Plotly dashboard, filtering and download
├── data/sensor_log.csv      # logged readings
└── utils/
    ├── sensor_simulator.py  # generates sensor readings
    ├── logger.py            # appends readings to CSV
    └── alert_manager.py     # email alerts with cooldown
```

## How to run

```bash
git clone https://github.com/bibid2003/smart-environment-logger.git
cd smart-environment-logger
pip install -r requirements.txt
```

**Optional email alerts.** Create a Gmail app password, then set it as environment variables (credentials are never stored in the code):

```bash
export ALERT_SENDER_EMAIL="you@gmail.com"
export ALERT_APP_PASSWORD="your-app-password"
export ALERT_RECEIVER_EMAIL="recipient@example.com"   # optional
```

Without them the logger still runs and simply skips the emails.

**Start logging:**

```bash
python main.py
```

**Open the dashboard** in a second terminal, then go to http://localhost:5120:

```bash
python dashboard.py
```

## Ideas to extend

- Replace the simulator with real sensors on a Raspberry Pi (for example a DHT22 and a PIR sensor)
- Store readings in SQLite instead of CSV
- Add unit tests for the threshold and cooldown logic

## Author

Bibid Biju · [Portfolio](https://bibid-biju-robotics.higgsfield.app)
