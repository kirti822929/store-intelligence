from app.metrics import get_metrics


def test_metrics():

    data = get_metrics()

    assert "entries" in data
    assert "exits" in data
    assert "occupancy" in data
    assert "unique_visitors" in data