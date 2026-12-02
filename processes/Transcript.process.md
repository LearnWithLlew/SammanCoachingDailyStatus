# Timestamped Superwhisper Transcript

Paths: see [Paths.md](./Paths.md).

Transcription is a script. Run it from the repo root:

```bash
python3 scripts/transcribe_day.py
```

It reads `CurrentClient.md`, moves the Team 1–3 and Learning Hour `.m4a` files from `~/Downloads` into the next workspace `Transcripts/DayNN/`, transcribes them one at a time with Superwhisper, writes `YYYY_MM_DD.<Team<number>|LearningHour>.transcript.md`, commits each transcript, and prints a summary.
Rerun it to resume: existing transcripts are skipped.
Options: `--downloads DIR`, `--date YYYY_MM_DD`, `--no-commit`.
It needs Superwhisper running and the `superwhisper` CLI on `PATH`.

If a recording is missing, report its exact path.
For an unrecorded Learning Hour with a downloaded meeting transcript, `learning-hour-transcript-YYYY-MM-DD.md` in `~/Downloads`, the script imports it and labels its provenance. Its speaker labels drift mid-session, so name speakers from what they say.
If a session was not recorded, ask the user for its details, add them to that team's transcript file with their provenance clearly labeled, and quote only what the user supplied.
When the script finishes, start a subagent to clean and enhance each transcript.

# Clean and Enhance Transcript

1. Review the Context directory for `Company.md` and `Team<number>.md`.
1. Identify the speakers.
1. When assigning speakers, account for the repeating rotation used in mob programming.
1. Correct misspelled names.
1. Apply the **Transcription glossary** in `Context/Company.md` (known mishearings → correct terms), and add any new mishearing you correct.

Commit the transcript file with the message `<CompanyName>: Enriched transcript for team X`.
