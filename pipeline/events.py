import json
from datetime import datetime

def create_event(
    person_id,
    event_type,
    zone_name
):

    event = {
        "visitor_id": str(person_id),
        "event_type": event_type,
        "zone": zone_name,
        "timestamp": datetime.now().isoformat()
    }

    print(json.dumps(event, indent=2))


create_event(
    1,
    "ENTRY",
    "STORE_ENTRY"
)