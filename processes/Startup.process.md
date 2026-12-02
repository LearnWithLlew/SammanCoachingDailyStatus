# Startup Process

Run once at the start of a new engagement, before the first [DailyStatus.process.md](./DailyStatus.process.md).
Paths: see [Paths.md](./Paths.md).

1. **Create the workspace folder.**
    Make `<Client>/<YYYY-MM>/` outside this repo, for example under `~/Coaching/`.
    Make sure it is inside a private git repository (`git init` one if needed); the process commits there.
1. **Point `CurrentClient.md` at it.**
    Write the workspace path (for example `~/Coaching/<Client>/<YYYY-MM>`) into `CurrentClient.md` in the repo root.
1. **Create the workspace files.**
    1. `Transcripts/`
    1. `Context/`
    1. `Drawings/`
    1. `normalized-references/`
    1. `LearningHours.md`: copy `templates/LearningHours.md`.
    1. `Lunch.md`: copy `templates/Lunch.md`.
    1. `.gitignore`: add `*.gmail.html`.
1. **Fill out `Context/Company.md`.**
    Ask the user for the company, product, domain, and goals of the engagement.
    On a return visit, start from the previous engagement's `Company.md` and ask what changed.
1. **Fill out `Context/Team<number>.md` for each team.**
    Ask for the team name, members, and what they work on.
    On a return visit, start from the previous engagement's team files and ask who joined or left.
    Take names and facts from the user.
1. **Add team photos to `Context/`.**
    Name each file `Team<number>_<Names>.png` or `.jpg`.
    Use [TeamDrawing.process.md](./TeamDrawing.process.md) to create the line portraits.
1. **Confirm tooling.**
    1. Superwhisper is installed and running.
    1. The `superwhisper` CLI is on `PATH` and `python3` is installed.
    1. `scripts/calendar_cli/` is set up (see its `README.md`).
    1. `python3` has `Pillow` for `make_gmail_copy.py`.
    1. Recordings land in `~/Downloads` as `Team 1.m4a`, `Team 2.m4a`, `Team 3.m4a`, and `Learning Hour.m4a`.
1. **Confirm the company name.**
    It is used in commit messages (`<CompanyName>: Day<Number>`).
1. **Ask for the first Learning Hour and the first lunch.**
    Add the Learning Hour title to the workspace `LearningHours.md` and the person to `Lunch.md`.
1. **Commit.**
    Use the message `<CompanyName>: Startup`.
