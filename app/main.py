from fastapi import FastAPI
from datetime import datetime

from app.models import Event
from app.ingestion import save_event
from app.metrics import get_metrics
from app.dwell import get_dwell_time
from app.funnel import get_funnel
from app.heatmap import get_heatmap
from app.anomalies import get_anomalies

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Store Intelligence System Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.post("/events/ingest")
def ingest_event(
    event: Event
):

    return save_event(event)


@app.get("/metrics")
def metrics():

    return get_metrics()


@app.get("/dwell/{visitor_id}")
def dwell(visitor_id: str):

    return get_dwell_time(visitor_id)


@app.get("/stores/{store_id}/metrics")
def store_metrics(store_id: str):

    return {
        "store_id": store_id,
        "metrics": get_metrics()
    }


@app.get("/stores/{store_id}/funnel")
def store_funnel(store_id: str):

    return {
        "store_id": store_id,
        "funnel": get_funnel()
    }


@app.get("/stores/{store_id}/heatmap")
def store_heatmap(store_id: str):

    return {
        "store_id": store_id,
        "heatmap": get_heatmap()
    }


@app.get("/stores/{store_id}/anomalies")
def store_anomalies(store_id: str):

    return {
        "store_id": store_id,
        "anomalies": get_anomalies()
    }   