# Daily Status Email Process

Paths: see [Paths.md](./Paths.md).

Create concise, manager-facing, Gmail-copyable HTML. Image decisions belong to [CreateImage.process.md](./CreateImage.process.md).

## Inputs and resume

1. Read only the validated Team 1–3 key-points files and the Learning Hour summary in `Transcripts/DayNN/`.
1. Read `templates/DailyStatus.template.html` for the structure and formatting of the email.
1. Use the approved Team 1–3 key-points files as the sole source for the email title, TL;DR, team headings, quotes, team content, and Tomorrow boxes.
1. Copy each team's heading and quote verbatim from the title candidates and quotes in its approved key-points file.
1. The overall email title is different: craft it to reflect either a common theme across the day's teams or the single most important key moment, rather than reusing one team's title candidate verbatim. Propose a few options in the `⭐ 1:` / `❌ n:` decision format and get approval before use. Ask this one question first, since the draft depends on it.
1. Use the approved Learning Hour summary as the sole source for the Learning Hour section.
1. Preserve user edits and approved references. Source every piece of evidence, quote, link, and outcome from approved files.
1. Lunch stays out of the email.

## File-first draft

1. After team key points and Learning Hour are approved, write the content draft directly to `Transcripts/DayNN/YYYY_MM_DD.DailyStatus.html`. Include the title, date, TL;DR, three team sections, Learning Hour, optional Tomorrow boxes, and useful validated resources only.
1. Use `Daily Status - Day N - <approved title candidate>`. Put each team's chosen approved quote verbatim immediately after its approved heading in a prominent Gmail-safe inline-styled blockquote; quotes must not remain buried or duplicated in body text.
1. Ask the user to review the file. Approval is required here because image concept selection builds on this content.
1. Open the HTML file in the default browser once per session for review.
1. When the user asks to hear the email, run `python3 scripts/read_html_page.py <file.html>` from the repo root. It speaks only the rendered text through `say`. Add `--print` to show the text instead.

## Image and final HTML

1. Run [CreateImage.process.md](./CreateImage.process.md) from the approved content draft. Add its inspected local image to the HTML for contextual review, then obtain approval before finalizing.
1. Update the same HTML file first, then link it for review. Use a numeric revision suffix only to protect an already approved reference.
1. Order: image; title/date; TL;DR; Team 1–3; Learning Hour; optional resources.
1. Iterate by editing the file before each review request.
1. After the final HTML is approved, always create and open the Gmail copy by running `python3 scripts/make_gmail_copy.py <file.html> --open` from the repo root, even if the user has not explicitly said they are sending it. This script is the only supported way to create the copy/paste email.
1. The script writes `YYYY_MM_DD.DailyStatus.gmail.html`, embeds local images as base64 JPEGs, and opens the result in Chrome. Tell the user to select all, copy, and paste into Gmail. If the source HTML changes, rerun the script to refresh the Gmail copy.
1. The generated `*.gmail.html` file is Git-ignored. Commit only the source HTML and project assets.
1. Commit with the message `<CompanyName>: Day<Number>`.


## Scannability

The email is read by managers in seconds, so keep every section short and structured.

1. **TL;DR:** one line for the day, plus one fragment per team naming only its main point, such as "Pinned the advanced-search query in tests." Not full sentences, no detail.
1. **Team section:** the approved heading, the quote, one summary sentence, then the approved key points as a `<ul>` with a bold lead label per `<li>`, then the Tomorrow box. No long paragraphs.
1. **Learning Hour:** one intro sentence, then a `<ul>` of bold-lead bullets (such as friction removed, what changed, first results, tomorrow), then hashtags. Do not paste the summary as one paragraph.
1. **Frame by the team's chosen title:** write each section around the focus in its approved title, such as readable tests, not around the tool used to get there. Do not feature AI, Copilot, or other tooling unless the title is about it.
1. **Edits in the email are final.** When the user reframes a section, do not push the change back into key-points or context files unless asked; mention the difference once.
1. Review in this order, one section at a time: TL;DR, Learning Hour, then teams, and ask which section is next.

## Code formatting

- Inline identifiers/flags: `<code>` with monospace font, light background, small padding/radius.
- Multi-line snippets: `<pre>` block (not inline `<code>`), monospace, light background, preserved line breaks and indentation.
- Multiple related bold-label sentences (e.g. "Automated setup: ...", "Shared pain: ..."): break into a `<ul>` list, one `<li>` per label, not one run-on paragraph.

## Editorial and HTML rules

- Emphasize lasting changes, emerging capabilities, useful patterns, and business relevance. Lead positively; express future outcomes as goals, not certainties.
- Use complete fragment HTML with inline styles and static markup.
- Use simple responsive markup, useful image alt text, and scannable headings, lists, quotes, and Tomorrow boxes.

After user approval, update a reusable template only when requested. Preserve proven structure and styling while removing day-specific content.
