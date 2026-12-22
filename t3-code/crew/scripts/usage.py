#!/usr/bin/env python3
"""Rank Crew's local T3 quota snapshots. No network calls, writes or dispatch."""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

MAX_AGE = timedelta(minutes=15)
RESERVE = 10  # percentage points in the tightest reported window

# Opus uses the Claude subscription. Antigravity's separate 3p limits don't apply.
ROUTES = {
    "claudeAgent": ("claude-opus-5-5", {"five_hour", "seven_day", "five_hour_opus", "seven_day_opus"}),
    "antigravity": ("gemini-4-neon", {"gemini-5h", "gemini-weekly"}),
    "codex": ("gpt-6.3-astra", {"primary", "secondary"}),
}


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError
    return result


def read_limits(directory, provider, now):
    """Return only allowlisted quota fields. Never print the provider cache."""
    try:
        data = json.loads((directory / (provider + ".json")).read_text(encoding="utf-8"))
        if data["instanceId"] != provider:
            return {"status": "unknown", "reason": "wrong provider"}
        if data.get("enabled") is False or data.get("installed") is False:
            return {"status": "unavailable"}
        usage = data["usageLimits"]
        checked = timestamp(usage["checkedAt"])
        age = now - checked
        if age < -timedelta(minutes=1) or age > MAX_AGE:
            return {"status": "unknown", "reason": "stale or future reading", "checkedAt": checked.isoformat()}

        windows = []
        for window in usage["windows"]:
            if window["id"] not in ROUTES[provider][1]:
                continue
            used = window["usedPercent"]
            if type(used) not in (int, float) or not 0 <= used <= 100:
                raise ValueError
            item = {"id": window["id"], "remainingPct": round(100 - used, 2)}
            if window.get("kind") in ("weekly", "session", "daily"):
                item["kind"] = window["kind"]
            if window.get("resetsAt") is not None:
                reset = timestamp(window["resetsAt"])
                if reset <= now:
                    return {"status": "unknown", "reason": "reset passed since reading"}
                item["resetsAt"] = reset.astimezone().isoformat(timespec="minutes")
            windows.append(item)
        if not windows:
            return {"status": "unknown", "reason": "no applicable limits"}
        left = min(item["remainingPct"] for item in windows)
        status = "exhausted" if left == 0 else "reserve" if left <= RESERVE else "eligible"
        return {"status": status, "tightestPct": left,
                "checkedAt": checked.astimezone().isoformat(timespec="seconds"), "windows": windows}
    except (OSError, KeyError, TypeError, ValueError, OverflowError, RecursionError):
        return {"status": "unknown", "reason": "missing or unreadable limits"}


def report(directory, now):
    rows = []
    for provider, (model, _) in ROUTES.items():
        row = read_limits(directory, provider, now)
        rows.append({"providerInstanceId": provider, "model": model, **row})
    return sorted(rows, key=lambda row: -row.get("tightestPct", -1))


if __name__ == "__main__":
    for route in report(Path.home() / ".t3" / "caches", datetime.now(timezone.utc)):
        print(json.dumps(route))
