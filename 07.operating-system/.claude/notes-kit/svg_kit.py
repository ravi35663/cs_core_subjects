"""
svg_kit.py - tiny helper for drawing note diagrams as SVG files.

Used by the text-to-notes agent. Same look as
07.operating-system/01.module/03.how-many-apps-can-run/*.svg

Usage (from a throwaway script):

    import sys; sys.path.insert(0, "<repo>/07.operating-system/.claude/notes-kit")
    from svg_kit import *

    parts = [title(360, 32, "Thread states")]
    parts += box(60, 70, 200, 80, "READY", "waiting for CPU", BLUE_BG, BLUE)
    parts += [arrow(260, 110, 460, 110), label(360, 100, "scheduler picks it")]
    save("/path/to/note/01-thread-states.svg", 720, 200, parts)

Preferred look (see style_example.py and style-example.svg):

    heading(410, 36, "Title")                              # title + underline
    banner(60, 60, 700, "The problem in one line", name=None)
    panel(20, 120, 380, 300, "Process", "what it is", "green", "process")
    step(45, 220, 1, "green", to=95) + card(95, 195, 185, 50, "cpu", "Running", "on CPU", "green")
    brace(290, 195, 315, 255) + icon_list(310, 195, 80, [("disk", "Disk"), ...])
    callout(20, 440, 380, "Why?", ["Short reason."], "green")
    banner(20, 520, 780, "The takeaway in one line", mark=True)
    # mark=True = yellow marker, "must remember". Also on card, callout, state_box, text.
    state_box(20, 100, 130, 95, "ready", "Ready", "needs the CPU", "blue")
    sketch_arrow(155, 147, 220, 147, "green")              # curve=(cx, cy) bends it
    notebook(40, 300, 300, "PCB", [("id", "Identity"), ...])
    icon(100, 60, "process", 30, "blue")                   # icon alone; names in icons.md
"""

import json
import math
import os

# Colour meaning stays the same in every note:
#   green = running / active / good      blue  = ready / normal item
#   amber = waiting / in progress        red   = problem / overload
#   gray  = idle / background            indigo = container / group
GREEN, GREEN_BG, GREEN_DARK = "#22c55e", "#dcfce7", "#166534"
BLUE, BLUE_BG, BLUE_DARK = "#3b82f6", "#dbeafe", "#1d4ed8"
AMBER, AMBER_BG, AMBER_DARK = "#f59e0b", "#fef3c7", "#92400e"
ORANGE = "#f97316"
RED, RED_BG, RED_DARK = "#ef4444", "#fee2e2", "#991b1b"
GRAY, GRAY_BG, GRAY_DARK = "#94a3b8", "#f1f5f9", "#334155"
INDIGO, INDIGO_BG, INDIGO_DARK = "#6366f1", "#e0e7ff", "#3730a3"
INK, MUTED, WHITE = "#0f172a", "#475569", "#ffffff"

# Handwritten look; falls back to the reader's own casual font.
FONT = 'font-family="Chalkboard SE, Comic Sans MS, Segoe Print, Comic Neue, cursive"'


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rect(x, y, w, h, fill, stroke="none", sw=2, rx=10):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def text(x, y, s, size=14, fill=INK, bold=False, anchor="start", mark=False):
    """Text. mark=True puts a yellow marker highlight behind it ("must remember")."""
    b = ' font-weight="bold"' if bold else ""
    place = f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"{b}'
    if not mark:
        return f'{place} fill="{fill}">{esc(s)}</text>'
    # The filter turns a copy of the text into the marker; the real text stays sharp on top.
    return (f'{place} filter="url(#mark)" aria-hidden="true">{esc(s)}</text>'
            f'{place} fill="{INK}">{esc(s)}</text>')


def title(x, y, s, anchor="middle"):
    """Big heading at the top of a diagram."""
    return text(x, y, s, 20, INK, True, anchor)


def label(x, y, s, anchor="middle"):
    """Small bold label, e.g. on an arrow."""
    return text(x, y, s, 13, INK, True, anchor)


def arrow(x1, y1, x2, y2, curve=None):
    """Straight arrow, or curved when curve=(cx, cy) is given."""
    if curve:
        cx, cy = curve
        return (f'<path d="M{x1},{y1} Q{cx},{cy} {x2},{y2}" fill="none" '
                f'stroke="#334155" stroke-width="2.5" marker-end="url(#arr)"/>')
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="#334155" stroke-width="2.5" marker-end="url(#arr)"/>')


def cross(x, y, size=9):
    """Red X mark, e.g. on a blocked path."""
    return [f'<line x1="{x-size}" y1="{y-size}" x2="{x+size}" y2="{y+size}" stroke="{RED}" stroke-width="4"/>',
            f'<line x1="{x-size}" y1="{y+size}" x2="{x+size}" y2="{y-size}" stroke="{RED}" stroke-width="4"/>']


def blocked(x1, y1, x2, y2, curve=None, mark=None):
    """Red dashed line for a forbidden path, with a red X at mark=(x, y)."""
    if curve:
        cx, cy = curve
        d = f'<path d="M{x1},{y1} Q{cx},{cy} {x2},{y2}" fill="none" '
    else:
        d = f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" '
    out = [d + f'stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 6"/>']
    if mark:
        out += cross(*mark)
    return out


def terminal(x, y, w, lines, error_last=True):
    """Dark terminal box. Lines are shown in order; the last one red if error_last."""
    h = 22 * len(lines) + 18
    out = [rect(x, y, w, h, "#0f172a", rx=8)]
    for i, s in enumerate(lines):
        col = "#fca5a5" if error_last and i == len(lines) - 1 else "#e2e8f0"
        out.append(f'<text x="{x + 16}" y="{y + 26 + i * 22}" font-size="14" fill="{col}" '
                   f'font-family="Menlo, Consolas, monospace">{esc(s)}</text>')
    return out


def box(x, y, w, h, heading, sub=None, fill=BLUE_BG, stroke=BLUE, pill=False):
    """Labelled box with a bold heading and an optional second line."""
    rx = h // 2 if pill else 10
    out = [rect(x, y, w, h, fill, stroke, 2.5, rx)]
    cy = y + h / 2 + (-4 if sub else 6)
    out.append(text(x + w / 2, cy, heading, 17, INK, True, "middle"))
    if sub:
        out.append(text(x + w / 2, cy + 22, sub, 13, GRAY_DARK, anchor="middle"))
    return out


def chip(x, y, w, h, s, fill=GREEN, color=WHITE, size=14):
    """Solid coloured block with centred text (apps, tasks, cores...)."""
    return [rect(x, y, w, h, fill, rx=6),
            text(x + w / 2, y + h / 2 + size * 0.35, s, size, color, True, "middle")]


def lane(x, y, name, items, colors, w=82, h=46):
    """Timeline row: 'Core 1  [A][B][A]...'. colors maps item -> fill."""
    out = [text(x, y + h / 2 + 5, name, 15, INK, True)]
    for i, it in enumerate(items):
        out += chip(x + 90 + i * w, y, w - 4, h, it, colors.get(it, BLUE))
    return out


def _load_icons():
    """Return (name -> line icon name from icons.md, line icon name -> SVG shapes)."""
    here = os.path.dirname(os.path.abspath(__file__))
    names = {}
    with open(os.path.join(here, "icons.md"), encoding="utf-8") as f:
        for line in f:
            cells = [c.strip() for c in line.split("|")]
            if len(cells) == 6 and cells[1] not in ("Name", ":--"):
                names[cells[1]] = cells[3]
    with open(os.path.join(here, "line-icons.json"), encoding="utf-8") as f:
        return names, json.load(f)


ICONS, LINE_ICONS = _load_icons()

# theme -> (outline and icon colour, light fill, heading colour)
THEMES = {
    "green": ("#16a34a", "#f0fdf4", "#15803d"),
    "blue": ("#2563eb", "#eff6ff", "#1d4ed8"),
    "amber": ("#d97706", "#fffbeb", "#b45309"),
    "red": ("#dc2626", "#fef2f2", "#b91c1c"),
    "gray": ("#64748b", "#f8fafc", "#334155"),
    "indigo": ("#6366f1", "#eef2ff", "#4338ca"),
    "purple": ("#7e22ce", "#faf5ff", "#6b21a8"),
}


def fit(s, size, width):
    """Largest font size up to `size` at which s fits in width (estimate)."""
    return min(size, max(9, round(width / (0.5 * max(len(str(s)), 1)), 1)))


def icon(cx, cy, name, size=28, theme="gray"):
    """Line icon centred on (cx, cy). name is from icons.md or line-icons.json."""
    key = ICONS.get(name, name)
    if key not in LINE_ICONS:
        raise KeyError(f"No icon named '{name}'. See icons.md and line-icons.json.")
    k = size / 24
    return (f'<g transform="translate({cx - size / 2:g} {cy - size / 2:g}) scale({k:g})" fill="none" '
            f'stroke="{THEMES[theme][0]}" stroke-width="{2 / max(k, 1):.2f}" stroke-linecap="round" '
            f'stroke-linejoin="round">{LINE_ICONS[key]}</g>')


def heading(cx, y, s, w=None):
    """Main title with a blue underline."""
    w = w or len(s) * 12
    return [text(cx, y, s, 24, INK, True, "middle"),
            f'<path d="M{cx - w / 2},{y + 11} Q{cx},{y + 8} {cx + w / 2},{y + 11}" fill="none" '
            f'stroke="{THEMES["blue"][0]}" stroke-width="3" stroke-linecap="round"/>']


def panel(x, y, w, h, s, sub=None, theme="blue", name=None):
    """Large outlined section with a coloured, underlined heading. Content starts at y + 75."""
    line, _, dark = THEMES[theme]
    size = fit(s, 19, w - 90)
    half = len(s) * size * 0.29
    cx = x + w / 2 + (16 if name else 0)
    out = [rect(x, y, w, h, WHITE, line, 2, 12), text(cx, y + 30, s, size, dark, True, "middle"),
           f'<line x1="{cx - half}" y1="{y + 38}" x2="{cx + half}" y2="{y + 38}" stroke="{line}" stroke-width="2"/>']
    if name:
        out.append(icon(cx - half - 22, y + 24, name, 26, theme))
    if sub:
        out.append(text(x + w / 2, y + 60, sub, fit(sub, 14, w - 30), INK, anchor="middle"))
    return out


def card(x, y, w, h, name, s, sub=None, theme="blue", mark=False):
    """Light tinted card: line icon on the left, coloured label, optional second line."""
    line, bg, dark = THEMES[theme]
    size = min(h - 14, 34)
    left = x + size + 22
    room = x + w - 8 - left
    out = [rect(x, y, w, h, bg, line, 1.8, 8), icon(x + 11 + size / 2, y + h / 2, name, size, theme)]
    if sub:
        out += [text(left, y + h / 2 - 3, s, fit(s, 16, room), dark, True, mark=mark),
                text(left, y + h / 2 + 15, sub, fit(sub, 13, room), INK)]
    else:
        out.append(text(left, y + h / 2 + 5, s, fit(s, 16, room), dark, True, mark=mark))
    return out


def step(cx, cy, n, theme="blue", to=None):
    """Numbered circle, with a short arrow to x = to (at least cx + 45) when given."""
    line = THEMES[theme][0]
    out = [f'<circle cx="{cx}" cy="{cy}" r="14" fill="{line}"/>',
           text(cx, cy + 5.5, n, 16, WHITE, True, "middle")]
    if to:
        out.append(f'<path d="M{cx + 21},{cy} H{to - 5} m-7,-5 l7,5 l-7,5" fill="none" stroke="{line}" '
                   'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    return out


def icon_list(x, y, w, items, theme="purple", row=30):
    """Bordered list. items = [("disk", "Disk"), ...]. Height = row * len(items)."""
    line, bg, dark = THEMES[theme]
    out = [rect(x, y, w, row * len(items), bg, line, 1.6, 8)]
    for i, (name, s) in enumerate(items):
        yy = y + i * row
        if i:
            out.append(f'<line x1="{x}" y1="{yy}" x2="{x + w}" y2="{yy}" stroke="{line}" stroke-width="1"/>')
        out += [icon(x + 22, yy + row / 2, name, 19, theme),
                text(x + 42, yy + row / 2 + 5, s, fit(s, 14, w - 50), dark)]
    return out


def brace(x, y1, y2, tip, theme="purple"):
    """Curly brace opening to the right, from y1 to y2, pointing left at y = tip."""
    return (f'<path d="M{x + 14},{y1} Q{x + 7},{y1} {x + 7},{y1 + 9} V{tip - 8} Q{x + 7},{tip} {x},{tip} '
            f'Q{x + 7},{tip} {x + 7},{tip + 8} V{y2 - 9} Q{x + 7},{y2} {x + 14},{y2}" fill="none" '
            f'stroke="{THEMES[theme][0]}" stroke-width="2" stroke-linecap="round"/>')


def callout(x, y, w, s, lines, theme="blue", name="tip", mark=False):
    """Icon, coloured heading, and 1-3 short lines. Height = 40 + 20 * len(lines)."""
    line, bg, dark = THEMES[theme]
    h = 40 + 20 * len(lines)
    room = w - 78
    out = [rect(x, y, w, h, bg, line, 2, 10), icon(x + 34, y + h / 2, name, 38, theme),
           text(x + 66, y + 25, s, fit(s, 16, room), dark, True, mark=mark)]
    return out + [text(x + 66, y + 47 + i * 20, t, fit(t, 14, room), INK) for i, t in enumerate(lines)]


def banner(x, y, w, s, theme="amber", name="star", mark=False):
    """One-line key message with an icon at both ends (name=None for none). Height 44."""
    line, bg, dark = THEMES[theme]
    out = [rect(x, y, w, 44, bg, line, 2, 10),
           text(x + w / 2, y + 28, s, fit(s, 17, w - 110), dark, True, "middle", mark)]
    if name:
        out += [icon(x + 28, y + 22, name, 26, theme), icon(x + w - 28, y + 22, name, 26, theme)]
    return out


def sketch_arrow(x1, y1, x2, y2, theme="gray", curve=None):
    """Thin sketch arrow with an open head, like step()."""
    c = THEMES[theme][0]
    fx, fy = curve or (x1, y1)
    a = math.atan2(y2 - fy, x2 - fx)
    h = [(x2 - 11 * math.cos(a + s), y2 - 11 * math.sin(a + s)) for s in (0.55, -0.55)]
    d = f"M{x1},{y1} Q{curve[0]},{curve[1]} {x2},{y2}" if curve else f"M{x1},{y1} L{x2},{y2}"
    st = f'fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
    return [f'<path d="{d}" {st}/>',
            f'<path d="M{h[0][0]:.1f},{h[0][1]:.1f} L{x2},{y2} L{h[1][0]:.1f},{h[1][1]:.1f}" {st}/>']


def state_box(x, y, w, h, name, s, sub, theme, sub2=None, mark=False):
    """State box: icon on top, bold name, one or two short lines. Height about 95 (110 with sub2)."""
    line, bg, dark = THEMES[theme]
    cx = x + w / 2
    out = [rect(x, y, w, h, bg, line, 2.2, 16), icon(cx, y + 26, name, 28, theme),
           text(cx, y + 60, s, 17, dark, True, "middle", mark), text(cx, y + 79, sub, 13, INK, anchor="middle")]
    if sub2:
        out.append(text(cx, y + 95, sub2, 13, INK, anchor="middle"))
    return out


def notebook(x, y, w, s, rows, theme="indigo", row=34, name="pcb", head=42):
    """Spiral notebook page: title, then ruled rows [(icon, label), ...]. Height = head + row*len + 10."""
    line, bg, dark = THEMES[theme]
    h = head + row * len(rows) + 10
    out = [rect(x + 6, y + 6, w, h, WHITE, line, 1.4, 10), rect(x, y, w, h, bg, line, 2.2, 10),
           f'<line x1="{x + 24}" y1="{y + 1}" x2="{x + 24}" y2="{y + h - 1}" stroke="{line}" stroke-width="1" stroke-dasharray="3 4"/>']
    n = max(3, int(h // 34))
    for i in range(n):
        yy = y + h * (i + 0.5) / n
        out += [f'<circle cx="{x + 12}" cy="{yy:.1f}" r="3.6" fill="{WHITE}" stroke="{line}" stroke-width="1.6"/>',
                f'<path d="M{x + 12},{yy:.1f} C{x - 2},{yy - 9:.1f} {x - 13},{yy - 4:.1f} {x - 9},{yy + 2:.1f}" fill="none" stroke="{line}" stroke-width="2" stroke-linecap="round"/>']
    out += [icon(x + 44, y + head / 2 + 1, name, 22, theme), text(x + 62, y + head / 2 + 7, s, 16, dark, True)]
    for i, (ic, t) in enumerate(rows):
        yy = y + head + i * row
        out += [f'<line x1="{x + 32}" y1="{yy}" x2="{x + w - 12}" y2="{yy}" stroke="{line}" stroke-width="1" opacity="0.55"/>',
                icon(x + 45, yy + row / 2, ic, 19, theme), text(x + 63, yy + row / 2 + 5, t, 14, INK)]
    return out


def legend(x, y, entries, gap=170):
    """entries = [("Using CPU", GREEN), ("Waiting", AMBER)]"""
    out = []
    for i, (s, col) in enumerate(entries):
        out += [rect(x + i * gap, y, 16, 16, col, rx=3), text(x + i * gap + 22, y + 13, s, 14)]
    return out


def note_box(x, y, w, lines, bold_last=True):
    """Light box holding an example or takeaway, one line per entry."""
    h = 24 * len(lines) + 22
    out = [rect(x, y, w, h, "#f8fafc", "#cbd5e1", 1.5)]
    for i, s in enumerate(lines):
        last = bold_last and i == len(lines) - 1
        out.append(text(x + 20, y + 30 + i * 24, s, 14, INK, last))
    return out


def save(path, w, h, parts):
    """Write the SVG file. parts is a list of strings from the helpers above."""
    flat = []
    for p in parts:
        flat.extend(p if isinstance(p, list) else [p])
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" {FONT}>\n'
           '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" '
           'markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
           '<path d="M0,0 L10,5 L0,10 z" fill="#334155"/></marker>'
           # Sized from the text itself, so it fits in any font.
           '<filter id="mark" x="-0.1" y="-0.1" width="1.2" height="1.2" primitiveUnits="objectBoundingBox">'
           '<feFlood x="-0.03" y="0.12" width="1.06" height="0.84" flood-color="#fde047"/></filter></defs>\n'
           f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
           + "\n".join(flat) + "\n</svg>\n")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    return path
