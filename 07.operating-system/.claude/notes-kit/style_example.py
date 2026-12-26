"""Draws style-example.svg: the look every new note image should follow.

Run: python3 style_example.py [output.svg]
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from svg_kit import *

p = heading(410, 38, "Program vs. process vs. thread")
p += banner(110, 64, 600, "Same software, three different layers.", name=None)

# Left: numbered cards, a brace, and a detail list
p += panel(20, 124, 470, 290, "How they build up", "From a stored file to running work", "green")
p += step(46, 226, 1, "gray", to=94) + card(94, 200, 172, 52, "program", "Program", "stored on disk", "gray")
p += step(46, 292, 2, "blue", to=94) + card(94, 266, 172, 52, "process", "Process", "own memory", "blue")
p += step(46, 358, 3, "green", to=94) + card(94, 332, 172, 52, "thread", "Thread", "runs on the CPU", "green")
p += [brace(273, 208, 376, 292)]
p += icon_list(296, 202, 178, [("memory", "Address space"), ("heap", "Heap"), ("code", "Code"),
                               ("file", "Open files"), ("id", "PID"), ("user", "Credentials")])

# Right: one idea with its own cards
p += panel(506, 124, 294, 290, "Each thread owns", "Private, never shared", "blue", "thread")
p += card(526, 200, 254, 42, "stack", "Stack", theme="blue")
p += card(526, 252, 254, 42, "register", "Registers", theme="blue")
p += card(526, 304, 254, 42, "how", "Program counter", theme="blue")
p += card(526, 356, 254, 42, "id", "Thread ID", theme="blue")

p += callout(20, 430, 382, "Why use processes?", ["Isolation: one crash does", "not stop the others."], "green", "isolate")
p += callout(418, 430, 382, "Why use threads?", ["Fast sharing: same memory,", "low overhead."], "blue", "share")
p += banner(20, 526, 780, "Processes isolate. Threads share.", mark=True)

save(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "style-example.svg"), 820, 588, p)
