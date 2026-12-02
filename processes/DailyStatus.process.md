# Daily Status Process

Paths: see [Paths.md](./Paths.md).

If this is the first day of the engagement (the workspace has no `Transcripts/Day01/`, or `Context/Company.md` is missing), read and follow [Startup.process.md](./Startup.process.md) before anything else.

Use chat only for brief progress notes, missing inputs, and approvals that block the next stage. Write every reviewable draft or result to its owning file, then link it instead of pasting its contents unless the user asks.

```mermaid
flowchart TD


    DS[DailyStatus.process.md] --> TR[Transcript.process.md] 
    TR --> WH[WhatHappened.process.md]
    WH --> KP[ExtractKeyPoints.process.md]
    DS --> LH[LearningHours.process.md]
    DS --> LU[Lunch.process.md]
    KP --> ED[Email.process.md: content draft]
    LH --> ED
    ED --> IM[CreateImage.process.md]
    IM --> ER[Email.process.md: final HTML review]
```

## Resume

Use git history to identify completed work.

1. Use [Transcript.process.md](./Transcript.process.md) to check transcript readiness and complete any required transcript work.
1. Audit context, what-happened files, key points, Learning Hour, lunch, image prompt/image, and HTML. Preserve user edits and resume at the first incomplete stage.
1. After completing the applicable owning process, report any missing required inputs. Do not block on optional inputs or repeat approved work.

## Run

1. For Teams 1–3, run [Transcript.process.md](./Transcript.process.md) when needed, then [WhatHappened.process.md](./WhatHappened.process.md), followed by [ExtractKeyPoints.process.md](./ExtractKeyPoints.process.md). Do each one in a subagent.
   - Run the team subagents in parallel. They leave git to you; you make each commit as its subagent reports, one at a time.
   - A subagent runs inline any step its process hands to a subagent.
1. Write each key-points file before requesting review.
1. Commit newly completed and validated team work with the exact message `. d creating key points for team X`.
   - Stage only that team's new process outputs.
   - Skip the commit if the team's work was already complete and this run made no changes.
1. Run [LearningHours.process.md](./LearningHours.process.md). Do this in a subagent.
1. Run [Lunch.process.md](./Lunch.process.md) once the key points are with the user for review. After recording today's lunch, replace the `Tomorrow:` line in `Lunch.md` with the next working day's calendar lunch person, or ask when the calendar says TBD.
1. Run [Email.process.md](./Email.process.md), which coordinates the file-first content draft, [CreateImage.process.md](./CreateImage.process.md), final HTML, and review. Do this in a subagent.

Pause only when the next stage requires an unapproved result; otherwise, continue.

Approval sequence for the day, asking one question at a time:

1. Key points: user picks titles, then the shaped files are approved.
1. Learning Hour summary and its "Tomorrow" line.
1. Overall email title.
1. Email content draft, reviewed section by section.
1. Image concept, style, then final image.
1. Final HTML.
