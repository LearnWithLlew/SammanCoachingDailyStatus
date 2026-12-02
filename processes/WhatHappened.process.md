# What Happened

Paths: see [Paths.md](./Paths.md).

Runs after the transcript is enriched and before [ExtractKeyPoints.process.md](./ExtractKeyPoints.process.md).
It is a neutral, high-level log of what the team worked on.
Ranking belongs to the key-points step.
It is also the only source the key-points step reads, so it must carry every finding and quote that step may need.

## Steps

1. Read the **entire** enriched transcript and `Context/Team<number>.md` if it exists.
1. Write `Transcripts/DayNN/YYYY_MM_DD.Team<number>.what-happened.md`.
1. Commit it with the message `<CompanyName>: what happened for team X`.

## Content

List the **high-level things the team worked on**, in the order they happened.
There is no target count. One theme is fine for a focused session, and six or seven is fine for a scattered one.
A theme is a major activity or goal, such as "Lean coffee" or "Choosing the starting work".
It is not a single step, question, or tool issue. Fold those into the theme they belong to.
The test for a theme is "is this something we were working on?" If not, it becomes a bullet.
Name each theme for the **activity**, not the topic, in 2–5 words.
"Lean coffee" is one theme however many topics it covers.
Under each theme, add short bullets of what happened inside it.
The last theme is what the team chose to do next, or where the session ended, when there is one.

### Quotes

Add 3–10 interesting quotes after the table.
Pick lines that show an "Ah-ha!" moment, a pain, a decision, or a key insight, not logistics.
Quote the enriched transcript verbatim, and attribute a speaker only with strong evidence.
Spread them across the session where the transcript allows.
Keep each quote short, and trim with an ellipsis rather than rewording.

### Keep it short

Before starting a new theme, run the merge test.
Is it the same activity, the same format, or the same underlying goal as the current theme?
If yes, make it bullets inside the current theme.
Split only when the activity or format changes, such as talking to doing, or pain capture to picking work.
A change of subject alone is not a split.

### Stay accurate

Talking is talking, and plans are plans.
Write "plans to mob tomorrow", never "mobbed", unless the team did it.

## Format

Use one table per file, in time order.

```markdown
# Team <number>: What Happened

| Theme | What happened | Why it matters |
| --- | --- | --- |
| **Lean coffee** | **Roles:** app versus DevOps unclear.<br>**Speed:** slow build and deploy. | Shows where the team hurts. |

## Quotes

> "Verbatim quote from the transcript." (Speaker, if clear)

> "Another verbatim quote."
```

1. **Theme:** 2–5 words, bold. No timestamps anywhere.
1. **What happened:** short bullets separated by `<br>`. Start each with a **bold lead word**, then terse plain English. Keep product, tool, and repo names.
1. **Why it matters:** one short phrase on the effect on the code, the team, or the learning. If there is no clear reason, write `-`.
1. Refer to "the team" or "the coach". Use a person's name only when the row makes no sense without it.
1. State only what the transcript supports.
1. **Quotes:** 3–10 verbatim lines, one blockquote each, below the table. Put a blank line between quotes so they render separately.
