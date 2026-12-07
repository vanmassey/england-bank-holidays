#!/usr/bin/env python3
"""Snapshot official England and Wales bank holiday dates."""

import json
from pathlib import Path
import sys
from urllib.error import URLError
from urllib.request import Request, urlopen


SOURCE = "https://www.gov.uk/bank-holidays.json"
OUTPUT = Path(__file__).parent / "data" / "latest.json"


def fetch_json(url):
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "england-bank-holidays/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            data = response.read(5 * 1024 * 1024 + 1)
    except (URLError, TimeoutError) as exc:
        raise RuntimeError(f"could not fetch GOV.UK bank holidays: {exc}") from exc
    if len(data) > 5 * 1024 * 1024:
        raise ValueError("response exceeds 5 MiB")
    return json.loads(data)


def normalize(payload):
    division = payload.get("england-and-wales")
    if not isinstance(division, dict) or not isinstance(division.get("events"), list):
        raise ValueError("GOV.UK response has no England and Wales event list")
    events = [
        {
            "title": event.get("title"),
            "date": event.get("date"),
            "notes": event.get("notes", ""),
            "bunting": event.get("bunting"),
        }
        for event in division["events"]
    ]
    events.sort(key=lambda event: event["date"] or "")
    return {
        "source": SOURCE,
        "division": "england-and-wales",
        "events": events,
    }


def main():
    try:
        snapshot = normalize(fetch_json(SOURCE))
        OUTPUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"england-bank-holidays: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(snapshot['events'])} dates to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
