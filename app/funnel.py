from app.database import cursor


def get_funnel():

    cursor.execute("""
    SELECT COUNT(DISTINCT visitor_id)
    FROM events
    WHERE event_type='ENTRY'
    """)
    entered_store = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(DISTINCT visitor_id)
    FROM events
    WHERE event_type='EXIT'
    """)
    completed_visit = cursor.fetchone()[0]

    return {
    "entered_store": entered_store,
    "completed_visit": completed_visit,
    "conversion_rate": (
        round(
            (
                min(completed_visit, entered_store)
                / entered_store
            ) * 100,
            2
        )
        if entered_store > 0 else 0
    )
}