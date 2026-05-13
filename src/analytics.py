from __future__ import annotations

import time
from typing import Any


def init_event_log() -> list[dict[str, Any]]:
    return []


def log_event(
    events: list[dict[str, Any]],
    event_name: str,
    elapsed_seconds: float,
    extra: dict[str, Any] | None = None,
) -> None:
    row: dict[str, Any] = {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "event": event_name,
        "elapsed_seconds": round(elapsed_seconds, 2),
    }
    if extra:
        row.update(extra)
    events.append(row)
