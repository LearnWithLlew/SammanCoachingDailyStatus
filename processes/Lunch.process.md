# Lunch Process

Paths: see [Paths.md](./Paths.md).

Lunch is recorded in `Lunch.md`.

1. Run `scripts/calendar_cli/calendar_cli.sh` from the repo root. It prints today's and the next working day's events as `time - title - people`. Find the `Lunch with ...` events: today's gives the person and place, and the next working day's gives tomorrow's lunch.
1. Read the workspace `Lunch.md`. A complete entry for today ends the interview.
1. Collect only missing facts, one atomic question at a time: weekday, person, place, and discussion. Infer known facts, including the person and place from today's calendar lunch event. Speak each question through macOS `say` using the displayed text.
1. Append the next numbered entry directly to `Lunch.md`, then ask the user to review that file. Email work continues during review.
1. On corrections, edit the existing entry rather than appending another; verify it appears exactly once.
1. Take tomorrow's lunch person from the calendar output. Ask only if there is no lunch event for the next working day. Add the name to `Lunch.md`. Check earlier visits for a lunch with them and note when it was.
1. Commit with the message `<CompanyName>: Lunches`.

Format:

```markdown
  1. Weekday - **Person** — Place
     Concise, scannable discussion summary with concrete topics and follow-ups.
```

Use weekday only and record supplied facts verbatim.

