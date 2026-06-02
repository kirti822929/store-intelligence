from app.database import cursor


def get_heatmap():

    cursor.execute("""
    SELECT zone, COUNT(*)
    FROM events
    WHERE event_type='ZONE_DWELL'
    GROUP BY zone
    ORDER BY COUNT(*) DESC
    """)

    rows = cursor.fetchall()

    return [
        {
            "zone": zone,
            "visit_count": count
        }
        for zone, count in rows
    ]