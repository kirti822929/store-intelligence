import json
from datetime import datetime


def create_event(
    visitor_id,
    event_type,
    zone=None
):

    event = {
        "visitor_id": str(visitor_id),
        "event_type": event_type,
        "timestamp": datetime.now().isoformat(),
        "zone": zone
    }

    with open(
        "events.jsonl",
        "a"
    ) as f:

        f.write(
            json.dumps(event)
            + "\n"
        )

    print(
        "Event Saved:",
        event
    )


# Test

create_event(
    1,
    "ENTRY",
    "STORE_ENTRY"
)

create_event(
    1,
    "ZONE_DWELL",
    "MAKEUP"
)