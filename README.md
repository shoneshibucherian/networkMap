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
