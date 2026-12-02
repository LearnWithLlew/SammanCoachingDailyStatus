#!/usr/bin/env python3
"""Transcribe a day's recordings with Superwhisper into the current workspace.

1. Reads CurrentClient.md (repo root) to find the workspace.
2. Moves Team 1/2/3 and Learning Hour .m4a files from Downloads into the next
   <workspace>/Transcripts/DayNN/. If Downloads has none, resumes the latest DayNN.
3. Copies a downloaded learning-hour-transcript-YYYY-MM-DD.md for --date into
   DayNN/YYYY_MM_DD.LearningHour.transcript.md, for days with no recording.
4. Transcribes each recording, one at a time, to
   DayNN/YYYY_MM_DD.<Name>.transcript.md, skipping transcripts that already exist.
5. Commits each transcript and prints a summary, listing missing recordings.

Usage: transcribe_day.py [--downloads DIR] [--date YYYY_MM_DD] [--no-commit]
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SUPERWHISPER_APP = "/Applications/superwhisper.app"
RECORDINGS = Path.home() / "Documents" / "superwhisper" / "recordings"
RECORDING_NAME = re.compile(r"^(team\s*([123])|learning\s*hour)\.m4a$", re.IGNORECASE)
EXPECTED = {
    "Team1": "Team 1.m4a",
    "Team2": "Team 2.m4a",
    "Team3": "Team 3.m4a",
    "LearningHour": "Learning hour.m4a",
}
START_TIMEOUT_SECONDS = 120
TRANSCRIBE_TIMEOUT_SECONDS = 3600


def workspace_dir():
    pointer = (REPO_ROOT / "CurrentClient.md").read_text().strip()
    return (REPO_ROOT / Path(pointer).expanduser()).resolve()


def canonical_name(filename):
    match = RECORDING_NAME.match(filename)
    if not match:
        return None
    return f"Team{match.group(2)}" if match.group(2) else "LearningHour"


def day_folders(transcripts_dir):
    return sorted(transcripts_dir.glob("Day[0-9][0-9]"))


def find_downloads(downloads_dir):
    if not downloads_dir.is_dir():
        return []
    return sorted(
        f for f in downloads_dir.iterdir() if f.is_file() and canonical_name(f.name)
    )


def pick_day_folder(transcripts_dir, found):
    existing = day_folders(transcripts_dir)
    if found:
        number = int(existing[-1].name[3:]) + 1 if existing else 1
        day = transcripts_dir / f"Day{number:02d}"
        day.mkdir(parents=True)
        return day
    if existing:
        return existing[-1]
    return None


def move_recordings(found, day_dir):
    for source in found:
        target = day_dir / source.name
        if target.exists():
            print(f"  ! {source.name} already in {day_dir.name}; left in Downloads")
            continue
        shutil.move(str(source), str(target))
        print(f"  moved {source.name} -> {day_dir.name}/")


def import_learning_hour_transcript(downloads_dir, day_dir, date):
    """Copy a downloaded meeting transcript in when Learning Hour has no audio."""
    source = downloads_dir / f"learning-hour-transcript-{date.replace('_', '-')}.md"
    output = day_dir / f"{date}.LearningHour.transcript.md"
    if not source.is_file() or output.exists():
        return None
    header = (
        f"# {output.stem}\n\n"
        f"Source: `{source.name}` (downloaded meeting transcript; no audio recorded)\n\n"
    )
    output.write_text(header + source.read_text())
    print(f"  copied {source.name} -> {day_dir.name}/{output.name}")
    return output


def run(*command):
    return subprocess.run(command, capture_output=True, text=True, check=True).stdout


def latest_record_id():
    history = json.loads(run("superwhisper", "history", "--limit", "1", "--json"))
    return history[0] if history else {}


def locate_meta(folder_name):
    meta = RECORDINGS / folder_name / "meta.json"
    if meta.is_file():
        return meta
    for line in run("mdfind", folder_name).splitlines():
        if "/recordings/" in line:
            candidate = Path(line) / "meta.json"
            if candidate.is_file():
                return candidate
    raise RuntimeError("could not locate Superwhisper metadata")


def transcribe(audio_path):
    """Send one file through Superwhisper and return the path of its meta.json."""
    previous_id = latest_record_id().get("id")
    subprocess.run(["open", "-a", SUPERWHISPER_APP, str(audio_path)], check=True)

    print(f"  waiting for Superwhisper to accept {audio_path.name}...")
    deadline = time.time() + START_TIMEOUT_SECONDS
    record = {}
    while time.time() < deadline:
        record = latest_record_id()
        if record.get("id") != previous_id and record.get("fromFile"):
            break
        time.sleep(2)
    else:
        raise RuntimeError("Superwhisper did not start a file transcription within 2 minutes")

    print(f"  transcribing (record {record['id']})...")
    deadline = time.time() + TRANSCRIBE_TIMEOUT_SECONDS
    while time.time() < deadline:
        detail = json.loads(run("superwhisper", "read", record["id"], "--json"))
        if detail.get("rawWordCount", 0) > 0:
            return locate_meta(detail["folderName"])
        time.sleep(10)
    raise RuntimeError("timed out waiting for the transcription to finish")


def timestamp(seconds):
    total = int(seconds)
    return f"{total // 3600:02d}:{total % 3600 // 60:02d}:{total % 60:02d}"


def clean_spacing(text):
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"([(\[{])\s+", r"\1", text)
    return re.sub(r"\s+([)\]}])", r"\1", text)


UNTIMED_CHUNK_WORDS = 60  # Superwhisper can emit trailing words with no real timing


def chunk_words(words):
    chunks, current, chunk_start = [], [], None
    for index, word in enumerate(words):
        if chunk_start is None:
            chunk_start = word["start"]
        current.append(word["text"])
        duration = word["end"] - chunk_start
        following = words[index + 1] if index + 1 < len(words) else None
        pause = following["start"] - word["end"] if following else 0
        sentence_end = re.search(r"[.!?][\"']?$", word["text"])
        window = index - UNTIMED_CHUNK_WORDS + 1
        untimed = (
            len(current) >= UNTIMED_CHUNK_WORDS
            and window >= 0
            and word["end"] - words[window]["start"] < 1
        )
        boundary = (
            untimed
            or (duration >= 12 and sentence_end)
            or duration >= 30
            or (duration >= 8 and pause >= 1.5)
            or following is None
        )
        if boundary:
            chunks.append((chunk_start, clean_spacing(" ".join(current)), untimed))
            current, chunk_start = [], None
    return chunks


def write_transcript(meta_path, output_path, source_name):
    meta = json.loads(meta_path.read_text())
    lines = [
        f"# {output_path.stem}",
        "",
        f"Source: `{source_name}`",
        "",
        f"Duration: {timestamp(meta['duration'] / 1000.0)}",
        "",
    ]
    for start, text, untimed in chunk_words(meta["segments"]):
        mark = "~" if untimed else ""
        lines += [f"[{mark}{timestamp(start)}] {text}", ""]
    output_path.write_text("\n".join(lines))


def commit(path, message):
    repo = Path(run("git", "-C", str(path.parent), "rev-parse", "--show-toplevel").strip())
    subprocess.run(["git", "-C", str(repo), "add", "--", str(path)], check=True)
    subprocess.run(["git", "-C", str(repo), "commit", "-m", message, "--", str(path)], check=True)


def commit_message(company, name):
    if name.startswith("Team"):
        return f"{company}: transcript for team {name[4:]}"
    return f"{company}: transcript for Learning Hour"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--downloads", type=Path, default=Path.home() / "Downloads")
    parser.add_argument("--date", default=datetime.now().strftime("%Y_%m_%d"))
    parser.add_argument("--no-commit", action="store_true")
    args = parser.parse_args()

    for tool in ("superwhisper", "open"):
        if not shutil.which(tool):
            sys.exit(f"missing required command: {tool}")

    workspace = workspace_dir()
    company = workspace.parent.name
    transcripts_dir = workspace / "Transcripts"
    transcripts_dir.mkdir(exist_ok=True)

    found = find_downloads(args.downloads)
    print(f"Workspace:        {workspace}")
    print(f"Recordings from:  {args.downloads} ({len(found)} found)")

    day_dir = pick_day_folder(transcripts_dir, found)
    if day_dir is None:
        sys.exit(f"No recordings in {args.downloads} and no DayNN folder to resume.")
    print(f"Output folder:    {day_dir}")
    move_recordings(found, day_dir)
    imported = import_learning_hour_transcript(args.downloads, day_dir, args.date)
    if imported and not args.no_commit:
        commit(imported, commit_message(company, "LearningHour"))

    audio_files = sorted(f for f in day_dir.iterdir() if canonical_name(f.name))
    results = []
    for audio in audio_files:
        name = canonical_name(audio.name)
        output = day_dir / f"{args.date}.{name}.transcript.md"
        print(f"\n{name}")
        if output.exists():
            print(f"  skipped, {output.name} exists")
            results.append((name, "skipped", output))
            continue
        try:
            meta_path = transcribe(audio)
            write_transcript(meta_path, output, audio.name)
            if not args.no_commit:
                commit(output, commit_message(company, name))
            results.append((name, "written", output))
        except (RuntimeError, subprocess.CalledProcessError) as error:
            print(f"  FAILED: {error}")
            results.append((name, "failed", output))

    for name in EXPECTED:
        output = day_dir / f"{args.date}.{name}.transcript.md"
        if output.exists() and name not in (n for n, _, _ in results):
            results.append((name, "imported", output))

    print("\nSummary")
    for name, status, output in results:
        print(f"  {status:8} {name:13} {output.relative_to(workspace)}")
    done = {name for name, _, _ in results}
    for name, filename in EXPECTED.items():
        if name not in done:
            print(f"  missing  {name:13} {args.downloads / filename}")
    if any(status == "failed" for _, status, _ in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
