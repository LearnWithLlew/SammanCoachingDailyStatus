# Driving Codex in cmux

Use this when a process hands work to Codex, such as image generation. This session and Codex both run as terminal tabs in cmux; the `cmux` CLI reads and types into other tabs.

## Find the Codex tab

1. `cmux identify` shows this session's pane and surface. `cmux tree` lists every surface; Codex is usually another tab in the same pane, titled with the working folder.
1. `cmux read-screen --surface <ref> --lines 15` confirms it: an idle Codex shows `› Ask Codex to do anything`, and a busy one shows `• Working (…)`.
1. Note the model line under the prompt. A `low` reasoning setting makes Codex rush; mention it if results come back weak.

## Send a request

1. Write everything Codex needs to a file first (prompt, inputs, output path), so the message stays one line.
1. Make the message a complete, bounded task: name the file to read, the exact output path, how many results to make (exactly one), "do not run any git commands", and "reply DONE with the path".
1. `cmux send --surface <ref> "<message>"`, then `cmux send-key --surface <ref> Enter`.
1. To change course mid-task, `cmux send-key --surface <ref> Escape` interrupts; then send the new request and say to ignore the previous one.

## Wait and collect

1. Wait with a background loop, never in the foreground: exit when the output file exists, or when the screen no longer shows `Working`, and print the screen on exit.
1. Read the screen when the loop exits. Codex may leave results only in its own folders (images print `Saved to: file:///…/.codex/generated_images/…`); copy the right one to the output path yourself.
1. Codex can keep working after it reports. Before committing or publishing a result, check that the file is still the one you inspected (size or modified time), and that Codex is idle.
1. Git stays with this session: commit Codex's outputs yourself.
