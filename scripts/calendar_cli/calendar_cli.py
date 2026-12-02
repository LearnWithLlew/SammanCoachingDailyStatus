#!/usr/bin/env python3
"""Show today's and the next working day's events from a Google Calendar secret iCal URL.

Output: time - event title - people (email)
"""
import ssl
import urllib.request
from datetime import date, datetime, time, timedelta
from pathlib import Path

import certifi
import icalendar
import recurring_ical_events

SETTINGS = Path(__file__).parent / "local.settings.txt"
MAX_PEOPLE = 5


def read_setting(key):
    for line in SETTINGS.read_text().splitlines():
        name, _, value = line.strip().partition("=")
        if name.strip() == key:
            return value.strip()
    return ""


def read_url():
    url = read_setting("ICAL_URL")
    if not url.startswith("http"):
        raise SystemExit(f"No ICAL_URL=https://... line found in {SETTINGS}")
    return url


ME = read_setting("MY_EMAIL").lower() if SETTINGS.is_file() else ""


def next_working_day(day):
    day += timedelta(days=1)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day


def day_bounds(day):
    tz = datetime.now().astimezone().tzinfo
    start = datetime.combine(day, time.min, tzinfo=tz)
    return start, start + timedelta(days=1)


def people(event):
    attendees = event.get("ATTENDEE", [])
    if not isinstance(attendees, list):
        attendees = [attendees]
    result = []
    for a in attendees:
        email = str(a).removeprefix("mailto:")
        if email.lower() == ME:
            continue
        name = a.params.get("CN", "")
        result.append(f"{name} ({email})" if name and name != email else f"({email})")
    extra = len(result) - MAX_PEOPLE
    shown = ", ".join(result[:MAX_PEOPLE])
    return f"{shown} +{extra} more" if extra > 0 else shown


def start_of(event):
    start = event["DTSTART"].dt
    if isinstance(start, datetime):
        return start.astimezone(), start.astimezone().strftime("%H:%M")
    return datetime.combine(start, time.min).astimezone(), "all day"


def print_day(calendar, day):
    start, end = day_bounds(day)
    events = [
        e for e in recurring_ical_events.of(calendar).between(start, end)
        if str(e.get("STATUS", "")).upper() != "CANCELLED"
        and isinstance(e["DTSTART"].dt, datetime)
    ]
    print(day.strftime("%A %Y-%m-%d"))
    if not events:
        print("  (nothing)")
    for sort_key, label, event in sorted(
        ((*start_of(e), e) for e in events), key=lambda t: t[0]
    ):
        line = f"  {label} - {event.get('SUMMARY', '(no title)')}"
        who = people(event)
        print(f"{line} - {who}" if who else line)


def main():
    with urllib.request.urlopen(read_url(), context=ssl.create_default_context(cafile=certifi.where())) as response:
        calendar = icalendar.Calendar.from_ical(response.read())
    today = date.today()
    print_day(calendar, today)
    print()
    print_day(calendar, next_working_day(today))


if __name__ == "__main__":
    main()
