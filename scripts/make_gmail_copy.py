#!/usr/bin/env python3
"""Make a Gmail-pasteable copy of a daily status HTML file.

Embeds each local image (`file:///` or a relative path) as a small base64 JPEG so the image travels
with a browser copy/paste. Writes FILE.gmail.html next to the source.

Usage: make_gmail_copy.py FILE.html [--width 1440] [--quality 80] [--open]
"""
import argparse
import base64
import io
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

from PIL import Image

IMG_SRC = re.compile(r'(<img\b[^>]*?\bsrc=")((?!data:|https?:)[^"]+)(")')


def embed(path, width, quality):
    image = Image.open(path).convert("RGB")
    if image.width > width:
        image = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, "JPEG", quality=quality, optimize=True)
    data = base64.b64encode(buffer.getvalue()).decode()
    return f"data:image/jpeg;base64,{data}", len(buffer.getvalue())


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("file", type=Path)
    parser.add_argument("--width", type=int, default=1440)
    parser.add_argument("--quality", type=int, default=80)
    parser.add_argument("--open", action="store_true", help="open the copy in Chrome")
    args = parser.parse_args()

    html = args.file.read_text()
    sizes = []

    def swap(match):
        path = Path(urllib.parse.unquote(match.group(2).removeprefix("file://")))
        if not path.is_absolute():
            path = args.file.parent / path
        uri, size = embed(path, args.width, args.quality)
        sizes.append(size)
        return match.group(1) + uri + match.group(3)

    result = IMG_SRC.sub(swap, html)
    if not sizes:
        sys.exit("no local image found")
    out = args.file.with_suffix(".gmail.html")
    out.write_text(result)
    print(f"wrote {out} ({len(sizes)} images, {sum(sizes) // 1024} KB)")
    if args.open:
        subprocess.run(["open", "-a", "Google Chrome", str(out)], check=True)


if __name__ == "__main__":
    main()
