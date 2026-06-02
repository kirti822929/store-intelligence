from app.database import cursor
from datetime import datetime


def get_dwell_time(visitor_id):

    cursor.execute(
        """
        SELECT event_time
        FROM events
        WHERE visitor_id=?
        AND event_type='ENTRY'
        ORDER BY id ASC
        LIMIT 1
        """,
        (visitor_id,)
    )

    entry_row = cursor.fetchone()

    cursor.execute(
        """
        SELECT event_time
        FROM events
        WHERE visitor_id=?
        AND event_type='EXIT'
        ORDER BY id DESC
        LIMIT 1
        """,
        (visitor_id,)
    )

    exit_row = cursor.fetchone()

    if not entry_row or not exit_row:
        return {
            "error": "ENTRY or EXIT not found"
        }

    entry_time = datetime.fromisoformat(
        entry_row[0]
    )

    exit_time = datetime.fromisoformat(
        exit_row[0]
    )

    dwell_seconds = (
        exit_time - entry_time
    ).total_seconds()

    return {
        "visitor_id": visitor_id,
        "dwell_seconds": dwell_seconds
    }