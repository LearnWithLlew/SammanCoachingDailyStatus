# End of Day Process

Paths: see [Paths.md](./Paths.md).

1. Run [DailyStatus.process.md](./DailyStatus.process.md)
1. Run [Lunch.process.md](./Lunch.process.md)

## `@AI` Review Prompts

When the user asks to review a draft, treat every line that begins with `@AI` as an instruction:

1. Address the instruction in the owning file, using transcripts or other approved evidence when needed.
2. Preserve the user's edits and intended direction.
3. Remove the `@AI` prompt after completing it.
4. Rescan the file and verify that no addressed `@AI` prompts remain.
