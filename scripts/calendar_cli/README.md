# Calendar CLI

This is the spec for a calendar CLI that shows what's happening today and the next working day on your Google Calendar. It is available from the CLI and the output would look like


time - event title - people (email)


## Status: built and working

Code lives in this folder:

- `calendar_cli.py` - the tool
- `calendar_cli.sh` - runs it from any directory using its own `.venv`
- `requirements.txt` - `icalendar`, `recurring-ical-events`, `certifi`
- `local.settings.txt` - holds `ICAL_URL` and `MY_EMAIL` (gitignored, never commit); start from `local.settings.example.txt`

Run it: `scripts/calendar_cli/calendar_cli.sh`

## Decisions

- **Python.** The logic is about 80 lines, and the libraries for iCal parsing are mature.
- **Secret iCal URL instead of the Google Calendar API.** The API needs a Google Cloud project, an OAuth consent screen and `credentials.json`. Apps in "Testing" status also have refresh tokens that expire every 7 days. The secret URL needs none of that. Get it from Calendar settings -> your calendar -> Integrate calendar -> "Secret address in iCal format".
- **Primary calendar only.**
- **Next working day** skips Saturday and Sunday (Friday rolls to Monday). Holidays are not handled.

## Behavior

- Shows today and the next working day, sorted by start time.
- Skips cancelled events and all-day events (travel and hotel stays were noise).
- People list excludes `MY_EMAIL`, shows the first 5 attendees, then `+N more` (`MAX_PEOPLE` in the script).

## What we learned

- The secret URL is effectively a password for the whole calendar. Keep it out of git and out of chat.
- The URL feed includes full attendee lists with emails, which is what makes the people column possible.
- The python.org Python on macOS fails SSL verification (`CERTIFICATE_VERIFY_FAILED`). Passing `certifi`'s CA bundle to `urllib` fixes it.
- Recurring events must be expanded, so `recurring-ical-events` is needed. Reading the raw feed is not enough.
- Big meetings list many distribution lists (names starting with `DL `), which add noise.

## Setup on a new machine

1. Copy `local.settings.example.txt` to `local.settings.txt` and fill in your secret iCal URL and email.
1. `cd scripts/calendar_cli && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
1. Run `./calendar_cli.sh`

## Possible next steps

- Filter out distribution lists (names starting with `DL `).
- Skip events you have declined.
- Symlink `calendar_cli.sh` onto the PATH (for example as `cal`).
- Handle holidays when picking the next working day.
