from app.database import conn, cursor


def save_event(event):

    cursor.execute(
        """
        INSERT INTO events (
            visitor_id,
            event_type,
            zone,
            camera_id
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            event.visitor_id,
            event.event_type,
            event.zone,
            event.camera_id
        )
    )

    conn.commit()

    cursor.execute(
        "SELECT COUNT(*) FROM events"
    )

    total_events = cursor.fetchone()[0]

    return {
        "message": "Event Saved",
        "total_events": total_events
    }