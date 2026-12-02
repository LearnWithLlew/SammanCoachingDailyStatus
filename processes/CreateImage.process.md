# Create Daily Status Image Process

Paths: see [Paths.md](./Paths.md).

Create one image for [Email.process.md](./Email.process.md). Concept, style, and final image approval each block the next stage.

1. Read the approved content draft and audit `Transcripts/DayNN/Images/` to avoid repeating approved work.
2. Offer 5–10 distinct concepts grounded in the content, then ask the user to choose one.
3. Offer 5–10 diverse visual styles, then ask the user to choose one. Choose styles different from the prior day's. Translate requests involving living artists or copyrighted properties into general visual traits.
4. Write the full prompt to `Transcripts/DayNN/Images/YYYY_MM_DD.ImagePrompt.md`; it needs no approval.
5. Generate `Transcripts/DayNN/Images/YYYY_MM_DD.Image.png` through Codex; see [Generating with Codex](#generating-with-codex). Inspect the output for concept, tone, unintended text or logos, clarity at email size, and crop suitability.
6. Notify the user through macOS `say` when generation finishes.
7. Include the selected concept title in the image as clear, readable display text.
8. Write literal alt text from the inspected output and add the image to the email using its full `file:///` path so it renders during browser review.
9. Verify the image has the macOS `com.apple.macl` browser-access attribute before local HTML review. If it is missing, copy the attribute from the latest working Daily Status image.
10. Ask the user to review the image in the email and approve it before finalizing the HTML.
11. If the user rejects an image, rename it to `YYYY_MM_DD.Image.rejected.N.png`, using the next available number, before generating its replacement.

Return the approved project-local `image_path` and `alt_text`.

## People

If the image includes people, use team members whose images and details appear in the `normalized-references` folder. Create JPEG files for uploads to keep file sizes low, and use different people from previous days when possible.

The user may name the people. Give each new person a normalized JPEG crop and a line in that day's `normalized-references/YYYY_MM_DD.daily-status-image-reference-map.md`. Some `Context/` photos named `.png` are HEIC; convert them with `sips -s format jpeg` before cropping.

## Generating with Codex

Codex runs in a cmux tab next to this session; drive it with [CodexInCmux.md](../guides/CodexInCmux.md). Send it the prompt file, any reference images, and `Transcripts/DayNN/Images/YYYY_MM_DD.Image.png` as the output path.
