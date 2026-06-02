from app.database import cursor


def get_metrics():

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM events
        WHERE event_type='ENTRY'
        """
    )

    entries = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM events
        WHERE event_type='EXIT'
        """
    )

    exits = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(DISTINCT visitor_id)
        FROM events
        """
    )

    unique_visitors = cursor.fetchone()[0]

    return {
        "entries": entries,
        "exits": exits,
        "occupancy": max(0, entries - exits),
        "unique_visitors": unique_visitors
    }