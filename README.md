# Geospace Network Mapping

## Overview

This project is designed to **visualize a global enterprise network** by generating **two distinct network maps** from the same underlying data source:

1. **Public Network Map** – A sanitized, high-level view intended for external or public-facing use.
2. **Internal Engineering Map** – A detailed, feature-rich view for network engineers and internal stakeholders.

The system integrates **Zabbix** for monitoring data, **Flask** as a middleware API layer, and **Grafana (Geomap plugin)** for visualization.

---

## Architecture

```
Zabbix Server
     │
     │  (API / Data Fetch)
     ▼
Flask API (geospace.py)
     │
     │  (Transformed + Enriched JSON)
     ▼
Grafana Geomap Plugin
     │
     ├── Public Network Map (limited details)
     └── Internal Engineering Map (full details)
```

---

## Key Goals

* Provide a **single source of truth** for network topology data
* Control **data exposure** based on audience (public vs internal)
* Enrich Zabbix data with **geographic and logical metadata**
* Serve data in a format **directly consumable by Grafana maps**

---

## Technology Stack

* **Backend API**: Flask (Python)
* **Monitoring Source**: Zabbix
* **Visualization**: Grafana (Geomap / Map Plugin)
* **Data Format**: JSON

# Setup Instructions

## 1. Configure the Database and Zabbix Server

Add the Zabbix server details (the source of the monitoring data) and the MongoDB connection details (where the data will be stored) in the `config.ini` file.

---

## 2. Add the Excel File

Place the Excel file containing the list of all monitoring links into the project folder.

Make sure that each city has a consistent naming convention throughout the file. For example, avoid having both `Panama` and `Panama City`; use only one standardized name.

---

## 3. Clear Old Database Tables

Before starting the application, remove any unused or outdated database tables by running:

```bash
python clearDB.py
```

---

## 4. Configure the Cron Job

Open the crontab editor:

```bash
crontab -e
```

Add the following line:

```bash
*/5 * * * * python -c "import loadMongo; loadMongo.load_data()"
```

This cron job executes every five minutes and is responsible for pulling data from the Zabbix server and storing it in MongoDB.

---

## 5. Start the API Service

Run the following command to start the API service required for Grafana visualization:

```bash
nohup python -u UpdatedGrafanInterface.py &
```

This command runs the application in the background.

---

## 6. Import Grafana Panels

Inside the `panel` folder, you will find the Grafana panel JSON files.

Import these JSON files into Grafana to visualize the collected monitoring data.