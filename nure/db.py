import json
import os

from nure.event import Event

DB_PATH = "/tmp/schedules.json"


def _load_db() -> dict:
    if not os.path.exists(DB_PATH):
        return {}
    with open(DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_db(data: dict) -> None:
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)


def delete_schedule(schedule_id: str) -> None:
    data = _load_db()
    data.pop(str(schedule_id), None)
    _save_db(data)


def create_schedule(schedule_id: str) -> None:
    data = _load_db()
    data[str(schedule_id)] = []
    _save_db(data)


def put_schedule(schedule_id: str, events: list[Event]) -> None:
    data = _load_db()
    items = data.setdefault(str(schedule_id), [])
    for event in events:
        items.append(
            {
                "title": event.title,
                "start_date": event.start_date,
                "start_time": event.start_time,
                "end_date": event.end_date,
                "end_time": event.end_time,
            }
        )
    _save_db(data)


def select(schedule_id: str, start_date: str) -> list[Event]:
    data = _load_db()
    items = data.get(str(schedule_id), [])
    events = [Event(**item) for item in items if item.get("start_date") == start_date]
    return sorted(events, key=lambda e: e.start_time)
