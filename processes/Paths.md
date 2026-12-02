# Paths

Read `CurrentClient.md` in the repo root first.
It holds the path to the current **workspace**, for example `~/Coaching/<Client>/<YYYY-MM>`.
The workspace lives outside this repo, in its own private git repository, so client data never lands here.
`CurrentClient.md` is Git-ignored; copy `CurrentClient.example.md` to create it.

## Shared (this repo)

1. **`processes/`**: every `*.process.md`
1. **`guides/`**: `MarkDown.style.md`, `CodexInCmux.md` (how to hand a task to Codex in a neighboring cmux tab), `MicroLearnings.md` (coaching moments the key points draw on)
1. **`templates/`**: `DailyStatus.template.html`, empty `LearningHours.md` and `Lunch.md`
1. **`scripts/`**: `transcribe_day.py`, `read_html_page.py` (speaks an HTML file's rendered text with `say`), `make_gmail_copy.py` (embeds the email's image for pasting into Gmail), `calendar_cli/` (today's and tomorrow's calendar events)
1. **`learning-hours/`**: one `<TopicName>/<TopicName>.md` page per Learning Hour topic

## Workspace (from `CurrentClient.md`)

1. **`Transcripts/DayNN/`**: daily transcripts, key points, images, status HTML
1. **`Context/`**: `Company.md`, `Team<number>.md`, team photos
1. **`Drawings/`**, **`normalized-references/`**, **`tmp/`**
1. **`LearningHours.md`, `Lunch.md`**: copy from `templates/` if missing

## Rules

1. A path starting `processes/`, `guides/`, `templates/`, `scripts/` or `learning-hours/` is **repo-root-relative**.
1. Any other bare path in a process file (`Context/…`, `Transcripts/DayNN/…`, `LearningHours.md`) is **workspace-relative**.
1. A `./` markdown link is relative to the file it is in.
1. Run shared scripts from the repo root, passing workspace paths.
1. Commit workspace files in the workspace's git repository, never in this one.
