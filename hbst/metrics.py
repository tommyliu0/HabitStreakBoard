from __future__ import annotations

from datetime import date


def completion_rate(logs: list[str]) -> float:
    if not logs:
        return 0.0
    days = sorted(date.fromisoformat(d) for d in logs)
    span = (days[-1] - days[0]).days + 1
    return round(len(days) / span * 100, 2) if span > 0 else 100.0

