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
"""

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

FONT = 'font-family="Helvetica, Arial, sans-serif"'


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rect(x, y, w, h, fill, stroke="none", sw=2, rx=10):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def text(x, y, s, size=14, fill=INK, bold=False, anchor="start"):
    b = ' font-weight="bold"' if bold else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}"{b}>{esc(s)}</text>')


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
           '<path d="M0,0 L10,5 L0,10 z" fill="#334155"/></marker></defs>\n'
           f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
           + "\n".join(flat) + "\n</svg>\n")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w") as f:
        f.write(svg)
    return path
