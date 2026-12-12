# What Is a Process?

> **Big idea:** A process is more than "a running program". It is an **OS-managed execution container** for a running program: one manageable unit the OS can schedule, protect, track, control, and clean up.

---

## Why Processes Are Needed

The OS needs a **clear handle** for every running program. Without it, the OS would struggle to schedule work, protect memory, track resources, debug problems, and clean up safely.

For every running program, the OS must track:

- **What code** is running
- **Which memory** belongs to it
- Current **CPU state**
- Open **files and sockets**
- **User and permissions**
- Current **state**: running, waiting, stopped, finished
- **CPU and memory usage**
- **Cleanup** responsibility

![A process is the OS's handle for a running program](./01-why-processes.svg)

Without the process abstraction:

| Area | Effect |
| :-- | :-- |
| Scheduling | Becomes **hard** |
| Protection | Becomes **hard** |
| Observation and debugging | Become **hard** |
| Cleanup | Becomes **unsafe** |

**Analogy:** A hospital gives every patient a file with a number. Doctors, nurses, and billing all use that one file to manage the patient.

> **Remember:** A process is the operating system's **handle** for a running program.

---

## Definition and Mental Model

A process is an **OS-managed execution container** for a running program.

| Program | Process |
| :-- | :-- |
| **Passive** file on disk | **Active** running instance of that file |
| Stored code, not running | Code the OS has started and manages |

**Analogy:** A recipe in a book is the program. Someone actually cooking from it, with a stove, pans, and ingredients, is the process.

A process includes **much more** than the program code:

| Part | What it holds |
| :-- | :-- |
| **Program code** | The executable instructions the process runs |
| **Memory view** | Allocated memory: code, data, heap, and stack |
| **CPU execution state** | Registers, program counter, stack pointer, needed to resume execution |
| **Open resources** | Files, sockets, pipes, and other resources in use |
| **Permissions** | The user and access rights that decide what it may do |
| **Scheduling state** | Current status, such as running, ready, or waiting |
| **Kernel metadata** | Extra kernel info, such as PID, parent process, and resource usage |

---

## How a Program Becomes a Process

A program on disk is **passive**. It holds the **bytes, machine instructions, static data, and executable metadata** needed to run, but it is just a file until the OS starts it.

When the program is **launched**, the OS creates a process from it:

1. **Allocates memory**.
2. Assigns a unique **Process ID (PID)**.
3. **Initializes the CPU execution state**.
4. Applies the right **permissions**.
5. Gives it **file and I/O handles**.
6. Places it in the right **scheduling state**.
7. Keeps **accounting** info, such as resource usage.

With these in place, the program becomes an **active, executing process**.

![How a program becomes a process](./02-program-to-process.svg)

### One Program, Many Processes

The **same program file** can produce **many separate processes**.

**Example:** A terminal program is one file on disk. Open two terminal windows and you get **two different process instances** of the same program.

![One program file, many processes](./03-one-program-many-processes.svg)

---

## Inside a Process

A process is not just code running. It is **code + memory + execution state + resources + OS metadata**.

![Inside a process](./04-inside-a-process.svg)

Its contents fall into three major parts.

### 1. Memory Parts

| Region | Holds |
| :-- | :-- |
| **Code / text** | Executable instructions |
| **Data** | Global and static data |
| **Heap** | Dynamic allocations |
| **Stack** | Function calls, local variables, return addresses |

- The **stack** stores **temporary function memory**. When a function does a temporary computation, its local work lives on the stack.
- The **heap** is **flexible runtime memory**. If a program needs memory dynamically while running, the heap is used.

**Example:** In `function sum(a, b) { const t = a + b; return t; }`, `t` lives on the stack. An array created with `new Array(1000)` at runtime comes from the heap.

### 2. Execution State

This records **where the process currently is** in its execution.

| Item | Meaning |
| :-- | :-- |
| **Program counter** | Address of the **next** machine instruction to execute |
| **Stack pointer** | Current stack position |
| **Registers** | Temporary CPU values |

- If a process runs for a while and then **waits for I/O**, the OS must know where to resume later. The **program counter** preserves that point.
- The **stack pointer** matters when function calls are active, including **nested calls** that build up stack frames.

**Analogy:** The program counter is a bookmark: close the book, and you know exactly which line to read next.

### 3. Resources and Identity

The OS also keeps resource and identity info for **management and control**:

- **Open file descriptors**
- **Sockets**
- **Signal handlers**
- **Credentials**, **user ID** and **group ID**
- **Resource limits**

| Item | Purpose |
| :-- | :-- |
| **File descriptor** | A non-negative integer the kernel uses to identify and track an open file, device, or network socket for a process |
| **Signal handler** | Runs when the process receives a signal, such as one to kill or pause it |
| **Credentials, UID, GID, limits** | Decide what the process **may do** and **how much** it may consume |

**Tip:** By convention, file descriptors `0`, `1`, and `2` are standard input, standard output, and standard error.

---

## PID and PPID

| Term | Stands for | Meaning |
| :-- | :-- | :-- |
| **PID** | Process ID | Uniquely identifies a process for OS tools and system calls |
| **PPID** | Parent Process ID | Identifies the parent process that created or started this one |

**Example:** When a shell starts a command:

- **Shell** -> parent process
- **Command** -> child process

**Tip:** `ps -o pid,ppid,comm` shows each process's PID, its parent's PID, and its command name.

---

## Parent and Child Processes

The parent-child link matters because processes often need to be **organized, waited on, cleaned up**, and shown as **process trees**.

- **Parent can wait** for the child.
- **Child reports its exit status** to the parent.
- **Tools show process trees**.
- **Supervisors manage workers**.
- **Zombies** happen when cleanup is missed.

A **zombie process** is a child that has **already finished**, but whose parent has **not yet collected** (or been notified about) its exit status.

![Parent and child processes](./05-parent-child.svg)

**Analogy:** A parent waits at the school gate to pick up the child. If no one comes, the child is "done" but still waiting at the gate.

> **Remember:** Cleanup is important. If it is missed, **zombie processes** can remain.

---

## App vs. Process

An app and a process are **not the same thing**.

| App | Process |
| :-- | :-- |
| **User-facing** | **OS-facing** |
| What users see and interact with | What the OS manages and runs |

A single **browser** app often runs as **many processes**, each with a specific job:

- Browser **main** process
- **Tab** processes
- **GPU** process
- **Network** process
- **Extension** processes

This split improves **performance, stability, and security**. Each process can have its **own PID**, and PIDs and PPIDs help the OS organize, track, and manage them all.

![One app, many processes](./06-app-vs-process.svg)

> **Remember:** Apps are for **users**. Processes are for the **OS**.

---

## How the OS Uses Processes

Processes make programs and tasks **manageable**: the OS represents them as processes and connects them to **CPU, memory, files, time, and credentials**.

| Use | What the OS does |
| :-- | :-- |
| **Scheduling** | Decides which process gets CPU time |
| **Protection** | Separates process address spaces using virtual memory |
| **Resource tracking** | Records usage such as memory, files, CPU time, and credentials |
| **Control** | Pauses, resumes, terminates, waits for, and inspects processes |
| **Cleanup** | Releases all resources of a process after it exits |

![How the OS uses processes](./07-os-uses-processes.svg)

---

## Real-World Examples

| Example | What the process does |
| :-- | :-- |
| `python app.py` | The **Python interpreter** process runs your file |
| **Browser tab** | Separate process for **crash safety** (isolation) |
| **Backend server** | A **master process** spawns **worker processes** |
| **Database** | The process **owns** buffers, files, and sockets |
| **Terminal command** | Shell **creates a child**, the command runs, then **exits** |

These show why the abstraction matters: it gives the OS a structured way to **manage execution, track resources, protect programs, and clean up** after work finishes.

---

## Summary

- A process is more than a running program. It is an **OS-managed execution container** for a running program.
- The OS uses processes because it needs a **manageable unit** for running work.
- A **program** is a passive file on disk; a **process** is an active running instance of it.
- The **same program file** can create many separate processes.
- A process contains **code, memory, execution state, resources, and OS metadata**.
- **PID** identifies a process; **PPID** identifies its parent.
- Parent-child links help with **waiting, exit status, process trees, supervision, and cleanup**.
- Processes help the OS **schedule, protect, track, control, and clean up** execution.

> **Core idea:** Processes make execution **manageable, observable, and safe**.
