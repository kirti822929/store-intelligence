from app.metrics import get_metrics
from app.heatmap import get_heatmap

def get_anomalies():

    metrics = get_metrics()
    heatmap = get_heatmap()

    anomalies = []

    if metrics["occupancy"] > 50:
        anomalies.append(
            "High store occupancy detected"
        )

    if metrics["exits"] > metrics["entries"]:
        anomalies.append(
            "More exits than entries detected"
        )

    total_visits = sum(
        zone["visit_count"]
        for zone in heatmap
    )

    if total_visits > metrics["unique_visitors"] * 5:
        anomalies.append(
            "Possible counting mismatch detected"
        )

    if not heatmap:
        anomalies.append(
            "No zone activity detected"
        )

    return anomalies