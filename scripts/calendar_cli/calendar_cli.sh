#!/usr/bin/env bash
# Run the calendar CLI from anywhere, using its own virtualenv.
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec "$dir/.venv/bin/python" "$dir/calendar_cli.py" "$@"
