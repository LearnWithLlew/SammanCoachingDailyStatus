---
name: process-learning-hours
description: Process Learning Hour entries and publish their validated manager-facing summaries.
---

# Learning Hours Process

Paths: see [Paths.md](./Paths.md).

1. **Identify today’s Learning Hour.**
   Ask the user if the topic is unknown.
1. **Find or create the topic details.**
   Look for `learning-hours/<TopicName>/<TopicName>.md`.
   If it is missing, run `processes/CreateLearningHourDetails.process.md`.
1. **Update the workspace `LearningHours.md`.**
   Add today’s entry without duplicating an existing entry.
1. **Write the transcript.**
   Save it to `Transcripts/DayNN/YYYY_MM_DD.LearningHour.transcript.md`.
1. **Write the manager-facing summary.**
   Save the section and learning hashtags to `Transcripts/DayNN/YYYY_MM_DD.LearningHour.md` before requesting review.
   Use natural first person where appropriate: `I gave a presentation about ... to ...`.
   State the subject, audience or purpose, and supported outcomes plainly.
   When the session builds something live, describe **how we built it** (how the room chose and steered the work) and **what we built**, and include its repo link and a screenshot saved to `Transcripts/DayNN/Images/`.
1. **Request review.**
   Approval is required before the section enters the email.
   Continue independent work while waiting.
1. **Ask what the user plans to teach tomorrow.**
   Add the title only to `LearningHours.md`.
1. **Commit the Learning Hour files.**
   Use the message `<CompanyName>: Learning Hour`.
