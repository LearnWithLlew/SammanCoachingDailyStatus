#!/usr/bin/env python3
"""Read the rendered text of an HTML file aloud with macOS `say`.

Usage: read_html_page.py FILE.html [--print] [--rate WPM] [--voice NAME]
  --print  show the text instead of speaking it
"""
import argparse
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

SKIP = {"script", "style", "head", "title"}
BLOCK = {"p", "div", "h1", "h2", "h3", "h4", "li", "blockquote", "br", "tr", "pre", "ul", "ol"}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        if tag in BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        if tag in BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def rendered_text(html):
    parser = TextExtractor()
    parser.feed(html)
    text = "".join(parser.parts).replace("\xa0", " ")
    lines = (" ".join(line.split()) for line in text.splitlines())
    return "\n".join(line for line in lines if line)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("file", type=Path)
    parser.add_argument("--print", action="store_true", dest="show")
    parser.add_argument("--rate", type=int)
    parser.add_argument("--voice")
    args = parser.parse_args()

    text = rendered_text(args.file.read_text())
    if args.show:
        print(text)
        return
    command = ["say"]
    if args.rate:
        command += ["-r", str(args.rate)]
    if args.voice:
        command += ["-v", args.voice]
    subprocess.run(command, input=text.encode(), check=True)


if __name__ == "__main__":
    sys.exit(main())
