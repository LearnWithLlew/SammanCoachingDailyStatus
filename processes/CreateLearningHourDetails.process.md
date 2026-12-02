---
name: create-learning-hour-details
description: Find or create a Learning Hour page and return its validated manager-facing summary.
---

# Create Learning Hour Details

1. Search `learning-hours/` (repo root) for the topic, allowing minor naming differences. Reuse a matching page.
2. If needed, ask for missing facts one question at a time. Speak each question with macOS `say`.
3. Write `learning-hours/<TopicName>/<TopicName>.md` with this structure:

   ```markdown
   # <Title>

   <Source type>: <source link>

   ## Summary
   <main summary>

   ## Workshop Parts
   <short learning progression, if applicable>

   ## Daily Status Summary
   <manager-facing paragraph and hashtags>
   ```

4. Optimize for scanning. Capture:
   - **Purpose:** why the topic matters.
   - **Progression:** the capabilities developed, not repository mechanics.
   - **Progress:** what happened, how far the group got, and what comes next.
5. Write the Daily Status Summary for managers in natural first person. State the purpose, capability, and progress in one compact paragraph, followed by a few relevant hashtags.
6. When relevant, emphasize hands-on proficiency and application to participants' own codebases. Never overstate completion or mastery.
7. Lightly edit for clarity and consistency while preserving the user's meaning and voice.
8. Save the draft, then speak one validation question with `say`. Revise until approved.
9. Return the approved summary and hashtags. Approval is required before email use.

For the existing Forest and Desert video, explain that the systems encourage different behaviors and that transformation moves from Desert toward Forest; do not turn it into prescribed behavior.
