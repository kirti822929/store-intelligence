import requests

API_URL = "http://127.0.0.1:8000/events/ingest"


def send_event(
    visitor_id,
    event_type,
    zone,
    camera_id=None
):

    payload = {
        "visitor_id": str(visitor_id),
        "event_type": event_type,
        "zone": zone,
        "camera_id": camera_id
    }

    response = requests.post(
        API_URL,
        json=payload
    )

    print(
        "API Response:",
        response.json()
    )