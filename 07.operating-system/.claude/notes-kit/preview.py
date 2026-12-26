"""Render full PNG previews of SVG files (macOS). qlmanage crops images that are not
square, so each SVG is first copied onto a square canvas.

Run: python3 preview.py <output-folder> <file.svg> [more.svg ...]
"""

import os
import re
import subprocess
import sys

out, files = sys.argv[1], sys.argv[2:]
os.makedirs(out, exist_ok=True)
copies = []
for path in files:
    with open(path, encoding="utf-8") as f:
        svg = f.read()
    tag = re.search(r"<svg[^>]*>", svg).group(0)
    side = max(float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', tag).groups())
    bare = re.sub(r'\s(width|height|viewBox)="[^"]*"', "", tag)[:-1]
    copy = os.path.join(out, os.path.basename(path))
    if os.path.abspath(copy) == os.path.abspath(path):
        sys.exit("The output folder must not be the folder that holds the SVG files.")
    with open(copy, "w", encoding="utf-8") as f:
        f.write(svg.replace(tag, f'{bare} width="1000" height="1000" viewBox="0 0 {side:g} {side:g}">', 1))
    copies.append(copy)
subprocess.run(["qlmanage", "-t", "-s", "1000", "-o", out, *copies], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for copy in copies:
    print(copy + ".png")
