from datetime import date

from hbst.cli import streak


def test_streak_simple_gap():
    logs = ["2025-05-01", "2025-05-02", "2025-05-04"]
    cur, lon = streak(logs)
    assert cur in (0, 1)  # depends on today
    assert lon == 2

