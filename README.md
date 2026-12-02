# Samman Coaching Daily Status

An AI-assisted process for writing a daily status email during a Samman technical coaching engagement.
Each day the coach records the team sessions and the Learning Hour.
The process turns those recordings into transcripts, a neutral "what happened" log, key points, a Learning Hour summary, an image and a Gmail-ready HTML email that managers can scan in seconds.
The coach approves each stage before the next one builds on it.

Start with [processes/DailyStatus.process.md](processes/DailyStatus.process.md).
In Claude Code, run `/daily-status`.

```mermaid
flowchart TD
    DS[DailyStatus] --> TR[Transcript]
    TR --> WH[WhatHappened]
    WH --> KP[ExtractKeyPoints]
    DS --> LH[LearningHours]
    DS --> LU[Lunch]
    KP --> ED[Email: content draft]
    LH --> ED
    ED --> IM[CreateImage]
    IM --> ER[Email: final HTML review]
```

## Layout

1. **`processes/`**: the process files the agent follows
1. **`guides/`**: markdown style, driving Codex in cmux, micro learnings
1. **`templates/`**: the email HTML template and empty per-engagement files
1. **`scripts/`**: transcription, Gmail copy, read-aloud and calendar helpers
1. **`learning-hours/`**: one page per Learning Hour topic

See [processes/Paths.md](processes/Paths.md) for how paths resolve.

## Client data stays out

Each engagement has a **workspace** outside this repo, in its own private git repository.
`CurrentClient.md` (Git-ignored) points at it.
Transcripts, context, photos and emails all live there.

## Setup

1. Copy `CurrentClient.example.md` to `CurrentClient.md`.
1. Run [processes/Startup.process.md](processes/Startup.process.md) for a new engagement.
1. Install the tools it checks for: macOS, [Superwhisper](https://superwhisper.com) and its CLI, `python3` with `Pillow`, Google Chrome, and optionally cmux with Codex for image generation.
1. Set up the calendar helper: [scripts/calendar_cli/README.md](scripts/calendar_cli/README.md).
