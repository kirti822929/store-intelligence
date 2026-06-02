# Store Intelligence System - Design Document

## Overview

This project implements an end-to-end Store Intelligence pipeline that converts CCTV footage into business analytics.

Pipeline:

CCTV Video
    ↓
YOLOv8 Detection + Tracking
    ↓
Entry/Exit Event Generation
    ↓
FastAPI Ingestion Layer
    ↓
SQLite Event Storage
    ↓
Analytics APIs
    ↓
Live Dashboard

---

## Components

### 1. Detection Layer

Responsible for:

- Person detection using YOLOv8
- Multi-object tracking
- Visitor ID assignment
- Entry/Exit detection using virtual line crossing

Files:

- pipeline/track_with_center.py
- pipeline/entry_exit.py

Output Event:

```json
{
  "visitor_id": "23",
  "event_type": "ENTRY",
  "zone": "STORE_ENTRY"
}
```

---

### 2. Event Stream

Structured events are sent to the ingestion API.

Endpoint:

POST /events/ingest

Purpose:

- Decouple detection from analytics
- Standardized event schema
- Real-time ingestion

---

### 3. Intelligence API

Built using FastAPI.

Responsibilities:

- Event ingestion
- Metrics calculation
- Funnel analytics
- Dwell time analytics
- Heatmap analytics
- Anomaly detection

Endpoints:

- /metrics
- /dwell/{visitor_id}
- /stores/{store_id}/metrics
- /stores/{store_id}/funnel
- /stores/{store_id}/heatmap
- /stores/{store_id}/anomalies

---

### 4. Storage Layer

SQLite database used for event persistence.

Table:

events

Columns:

- id
- visitor_id
- event_type
- zone
- event_time

---

### 5. Dashboard

Implemented using Streamlit.

Displays:

- Entries
- Exits
- Occupancy
- Unique Visitors

Dashboard updates automatically using live API data.

---

## Architecture Diagram

YOLOv8
   ↓
Tracking
   ↓
Entry/Exit Logic
   ↓
Event API
   ↓
SQLite
   ↓
Analytics APIs
   ↓
Dashboard

---

## Deployment

Containerized using Docker.

Services:

- FastAPI Application
- SQLite Storage

Run:

docker compose up --build
