"""Persist aggregate daily clone counts; no client identifiers or telemetry."""
import json
import sys
from datetime import date
from pathlib import Path

path = Path("assets/ppa-clones.json")
payload = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
daily = old.get("daily", {})
rows = payload["clones"]
if not isinstance(rows, list):
    raise ValueError("Expected a daily clone series")
for row in rows:
    day = date.fromisoformat(row["timestamp"][:10]).isoformat()
    count = row["count"]
    if type(count) is not int or count < 0:
        raise ValueError("Invalid count")
    daily[day] = count
for key in ("count", "uniques"):
    if type(payload[key]) is not int or payload[key] < 0:
        raise ValueError("Invalid aggregate")
if not daily:
    raise ValueError("No clone history returned")
output = {
    "clones_14d": payload["count"],
    "unique_cloners_14d": payload["uniques"],
    "recorded_clones": sum(daily.values()),
    "history_from": min(daily),
    "history_through": max(daily),
    "daily": dict(sorted(daily.items())),
}
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
