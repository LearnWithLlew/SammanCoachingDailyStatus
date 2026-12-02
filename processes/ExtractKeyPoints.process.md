# Extract Team Key Points

Paths: see [Paths.md](./Paths.md).

## Process
You are going to create the key points document with multiple options for each section. The user will then review and edit by deleting options or editing the text as they see fit.

Over-generate the **options**, but write each option in the style reviewers' edits converge on:

1. **Concrete findings, not process.** Say where the pain or progress is, with real places: tests, code areas, tools, roles.
1. **Plain team voice.** Write what the team's situation is, such as "Rushed team doesn't feel it has time to fix the code". Use the team's own plain words.
1. **One idea per option.** The user deletes whole options, so each must stand alone.
1. **Cut logistics.** Run times, setup steps, and who owns what appear only when they are the finding.
1. **Tomorrow is first person.** Write it as the coach: what we will build or try next, and why, such as "I believe this will uncover...".

## Steps:

1. Read the `Team<number>.what-happened.md` file for that day, `Context/Team<number>.md`, and `guides/MicroLearnings.md`. Do **not** read the transcript. Pull key points from the what-happened table and quotes from its Quotes section. If something is missing, fix the what-happened file instead of going to the transcript.
1. Write `Transcripts/DayNN/YYYY_MM_DD.Team<number>.key-points.md` before asking the user to review it. 
1. Include one two-sentence summary per main objective (offer 1–2 objectives as options), plus 2–4 distinct team-member quote candidates, 4–6 key point options, 2–3 Tomorrow options, exactly 3 title candidates in Title Case, in this order: (1) very positive, what the team achieved; (2) mechanical, what the team did; (3) coachy, what the team is learning, and relevant learning hashtags. The user will delete down to about one objective, 1–2 quotes, 3 key points, 1 Tomorrow, and 1 title.
1. Review the context documents and update them with relevant information including: New team member names, names of areas of the code we are working in, general things we are working on for the course of the 2 weeks. Keep these high-level and concise.
1. Ask the user to review. Approval is required before email use; continue independent work while waiting when possible.
1. The user picks a title in each file. Commit that state, then **shape** the file to the chosen title: keep only the objective, quotes, and key points that serve it, and drop the rest.
   - Target: one objective, 1–2 quotes, 3 key points, 1 Tomorrow, and only the hashtags that match the kept points.
   - Keep the chosen title and the user's wording unchanged.
   - Leave the shaped file uncommitted so the user can review the diff, then commit it after approval.
1. After validation, commit the key-points file with the message `<CompanyName>: key points for team X`. 

## Last Day of a Visit
On the final session, drop the Tomorrow section; nothing comes next.
After the titles are picked, hold a **Coach Interview**: ask the user, one team at a time, what the team learned over the visit and what they hope sticks.
Write their answer as `## Overall Recap` in place of Tomorrow, in first person, close to their own words.

## Updating Context
After the user approves the shaped key points document, update the appropriate `Context/Team<number>.md` file with the key points, quotes, and learning hashtags.

## Quotes
Quotes are copied verbatim from the Quotes section of the what-happened file. Do not add quotes that are not there. Attribute only with strong evidence. 
A quote should be an "Ah-ha!" moment or a key insight from a team member related to the theme of the day.

## Summary
Identify each **main objective** the team worked on that day.
For each objective, write exactly two short sentences:

1. **What we did:** State the concrete accomplishment or progress in plain language.
2. **What we found:** Name the specific places or results, such as which tests, which code, which tools. Do not explain the coaching moment here.

Format each objective as its own section:

```markdown
[Objective: <objective>, Coaching Moment: <coaching moment>]
Summary <what we did>. <why the coaching moment matters>.
```

When the objective is primarily a business achievement, use `Business Impact` instead:

```markdown
[Objective: <objective>, Business Impact: <business impact>]
Summary <what we did>. <why the business impact matters>.
```

Always include either `Coaching Moment` or `Business Impact` in the bracketed label. The label is for the coach only, so the summary sentences need not restate it.

Usually include one objective. Fold related findings, such as pain in the tests and pain in the code, into that one objective.
Offer a second as an option only when the team has a clearly different goal.
Fold minor tasks, troubleshooting steps, and implementation details into the main objective.
Keep each objective under 50 words and write for a manager or business reader.
Check `guides/MicroLearnings.md` for relevant coaching moments.

Before finalizing each objective, verify:

- What did the team do?
  - Why a business reader should care, for a business achievement
  - Its relevance as a coaching moment, otherwise

After writing the summary, reuse the objective and the coaching moment or business impact in its wording.

## Formatting
Make the results terse and scannable.
Use plain English while preserving company-specific product, tool, repository, and software names such as `<ProductName>`, `<InternalTool>`, and `<RepoName>`.
Lead sentences, headings, and key points with the most important words; do not bury the outcome behind background or setup.
Use short sentences, descriptive labels, and selective bolding to make the meaning visible at a glance.
Use one Markdown source sentence per line.
Examples below.

```markdown
# [Positive Title: What the Team Achieved]
# [Mechanical Title: What the Team Did]
# [Coachy Title: What the Team Is Learning]

## Summary
[Objective: Main objective, Business Impact: concise business impact]
Summary What the team did. Why the business impact matters.
[Objective: Optional second objective, Coaching Moment: relevant coaching moment]
Summary What the team did. Why the coaching moment matters.

## Quotes
> "Quote1"
> "Quote2"

## Key Points
1. **What we did:** and concise point with **key terms** bolded.

## Learning HashTags
[Comma-separated hashtags]

## Tomorrow
- **<concrete action>**
```

On the last day, `## Overall Recap` replaces `## Tomorrow`; see **Last Day of a Visit**.

When done, have a subagent review the output and edit for scannability and conciseness.