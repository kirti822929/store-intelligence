# 🏪 Store Intelligence System

A real-time retail analytics pipeline built for the Purple Tech Challenge 2026.

The system processes CCTV footage, detects and tracks visitors, generates entry/exit events, stores events in a database, computes business metrics, exposes analytics APIs, and displays live metrics through a dashboard.

---

# Architecture

Raw CCTV Video
↓
YOLOv8 Detection
↓
Multi-Object Tracking
↓
Entry / Exit Detection
↓
Event Stream
↓
FastAPI Intelligence API
↓
SQLite Database
↓
Live Dashboard

---

# Features

## Detection Layer
- YOLOv8 person detection
- Visitor tracking using persistent IDs
- Entry detection
- Exit detection

## Event Stream
- Structured event generation
- Visitor ID
- Event type
- Zone information

## Intelligence API
- Store Metrics
- Dwell Time
- Funnel Analytics
- Heatmap Analytics
- Anomaly Detection

## Live Dashboard
- Real-time Entries
- Real-time Exits
- Occupancy Monitoring
- Unique Visitor Count

## Deployment
- Dockerized application
- Docker Compose support

---

# Tech Stack

- Python 3.13
- YOLOv8 (Ultralytics)
- FastAPI
- SQLite
- Streamlit
- Docker
- OpenCV
- NumPy

---

# Project Structure

```text
store-intelligence/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── ingestion.py
│   ├── metrics.py
│   ├── dwell.py
│   ├── funnel.py
│   ├── heatmap.py
│   └── anomalies.py
│
├── pipeline/
│   ├── track_with_center.py
│   ├── entry_exit.py
│   ├── event_sender.py
│   └── zones.py
│
├── dashboard.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── store.db
└── README.md
```

---

# Event Schema

```json
{
  "visitor_id": "87",
  "event_type": "ENTRY",
  "zone": "STORE_ENTRY"
}
```

---

# API Endpoints

## Health

```http
GET /health
```

## Event Ingestion

```http
POST /events/ingest
```

## Metrics

```http
GET /metrics
```

## Dwell Time

```http
GET /dwell/{visitor_id}
```

## Store Metrics

```http
GET /stores/{store_id}/metrics
```

## Funnel Analytics

```http
GET /stores/{store_id}/funnel
```

## Heatmap Analytics

```http
GET /stores/{store_id}/heatmap
```

## Anomaly Detection

```http
GET /stores/{store_id}/anomalies
```

---

# Running Locally

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start FastAPI:

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Run Dashboard

```bash
streamlit run dashboard.py
```

Open:

```text
http://localhost:8501
```

---

# Docker Deployment

Build and run:

```bash
docker compose up --build
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Sample Metrics Output

```json
{
  "entries": 6,
  "exits": 9,
  "occupancy": 0,
  "unique_visitors": 9
}
```

---

# Challenge Deliverables Completed

- Detection Layer ✅
- Event Stream ✅
- Intelligence API ✅
- Live Dashboard ✅
- Docker Compose Deployment ✅

---

# Author

Kirti Vishwakarma

Purple Tech Challenge 2026 Submission