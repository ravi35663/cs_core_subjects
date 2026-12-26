# Icon list for notes

One name = one meaning, in every note and every image.

- **Text icon:** the emoji used in the `.md` text.
- **Image icon:** the line icon used in the SVGs. `svg_kit.py` reads this table, so `icon(x, y, "process")` draws the `cog` line icon.

To add a row, pick an unused emoji and an image icon that exists in `line-icons.json`. That file also holds everyday icons that need no row (`chef-hat`, `book-open`, `house`, `keyboard`, `users`, `star`, `zap`, ...); use them by their own name.

Line icons are from [Lucide](https://lucide.dev) (ISC licence, see `line-icons.LICENSE`).

## Note structure

| Name | Text icon | Image icon | Use it for |
| :-- | :-- | :-- | :-- |
| idea | 🎯 | target | Big idea |
| remember | 📌 | pin | Remember, key takeaway |
| tip | 💡 | lightbulb | Tip |
| warning | ⚠️ | triangle-alert | Gotcha, common mistake |
| fix | 🔧 | wrench | Correction |
| add | ➕ | plus | Added point |
| example | 🌍 | globe | Real-life example |
| compare | ⚖️ | scale | X vs. Y, trade-off |
| why | 🤔 | circle-question-mark | Why it is needed |
| how | 🪜 | list-ordered | Steps, how it works, program counter |
| interview | 🎤 | mic | Interview questions |
| summary | 📝 | notebook-pen | Summary |

## State and result

| Name | Text icon | Image icon | Use it for |
| :-- | :-- | :-- | :-- |
| ok | ✅ | circle-check | Works, allowed, correct |
| no | ❌ | circle-x | Fails, blocked, missing |
| running | 🏃 | play | Running, active |
| ready | 🙋 | hand | Ready, waiting for its turn |
| waiting | ⏳ | hourglass | Waiting for I/O or an event |
| terminated | 🛑 | octagon-x | Terminated, killed |
| paused | ⏸️ | pause | Stopped process: paused, can resume |
| new | ✨ | sparkles | New, just being created |
| zombie | 🧟 | archive | Zombie: finished, only its record is left |
| crash | 💥 | bomb | Crash, failure |
| fast | 🚀 | rocket | Fast, low overhead |
| slow | 🐢 | turtle | Slow, high overhead |

## Operating system

| Name | Text icon | Image icon | Use it for |
| :-- | :-- | :-- | :-- |
| os | 🖥️ | monitor | Operating system, computer |
| kernel | 👑 | crown | Kernel, kernel mode |
| user | 👤 | user | User, user mode, credentials |
| program | 💿 | disc-3 | Program, stored software |
| process | ⚙️ | cog | Process |
| pcb | 📋 | clipboard-list | PCB, the kernel's record of a process |
| child | 👶 | baby | Child process |
| orphan | 🧍 | unlink | Orphan: still running, but its parent is gone |
| shell | 🐚 | square-terminal | Shell, terminal, command line |
| thread | 🧵 | spool | Thread |
| cpu | ⚡ | cpu | CPU, core, execution |
| memory | 🧠 | memory-stick | RAM, address space |
| disk | 💾 | hard-drive | Disk, storage |
| code | 📜 | scroll-text | Code, instructions |
| data | 📊 | chart-column | Data, global variables |
| heap | 🧺 | boxes | Heap |
| stack | 🥞 | layers | Stack |
| register | 🔢 | binary | Registers |
| id | 🪪 | id-card | PID, TID, any ID |
| file | 📄 | file-text | File |
| folder | 📁 | folder | Folder |
| device | 🖨️ | printer | Device, hardware |
| schedule | 📅 | calendar-clock | Scheduling |
| switch | 🔄 | refresh-cw | Context switch |
| queue | 🎟️ | ticket | Queue, waiting line |
| signal | 🔔 | bell | Signal (SIGSTOP, SIGCONT, ...) |
| time | ⏰ | clock | Time slice, timer |
| cleanup | 🧹 | brush-cleaning | Cleanup, garbage collection |
| limit | 🚧 | gauge | Limit, quota |

## Relations and safety

| Name | Text icon | Image icon | Use it for |
| :-- | :-- | :-- | :-- |
| isolate | 🧱 | brick-wall | Isolation, boundary |
| share | 🤝 | handshake | Sharing |
| message | 📞 | phone | IPC, message passing |
| protect | 🛡️ | shield | Protection, security |
| lock | 🔒 | lock | Lock, mutex, permission |
| race | 🏁 | flag | Race condition |
| deadlock | ⛓️ | link | Deadlock |

## Software and code

| Name | Text icon | Image icon | Use it for |
| :-- | :-- | :-- | :-- |
| app | 📱 | smartphone | App |
| browser | 🌐 | app-window | Browser, web |
| server | 🗄️ | server | Server, backend |
| network | 📡 | wifi | Network, request |
| database | 🛢️ | database | Database |
| container | 📦 | package | Container, module, package |
| editor | ✏️ | pencil | Text editor, writing |
| function | 🧩 | puzzle | Function, component |
| loop | 🔁 | repeat | Loop, event loop, recursion |
| search | 🔍 | search | Search, lookup |
| sort | 🔀 | arrow-down-up | Sorting, ordering |
| tree | 🌳 | network | Tree |
| graph | 🕸️ | waypoints | Graph |
| key | 🔑 | key-round | Key, hash map |
| growth | 📈 | trending-up | Complexity, Big-O |
