# Program vs. Process vs. Thread: What Is the Difference?

> **Big idea:** A program is **stored**. A process is **running**. A thread is **executing inside a process**. Processes **isolate** by default; threads **share** by default.

---

## Why Compare Them?

The three terms are closely related, but they do not mean the same thing. They describe different **layers** of running software.

| Term | Short meaning | Analogy |
| :-- | :-- | :-- |
| **Program** | Stored software | A recipe in a book |
| **Process** | OS-managed running instance of a program | A kitchen set up to cook that recipe |
| **Thread** | Execution path inside a process | A cook working in that kitchen |

The common line is: *"a program is passive, a process is active, and a thread is a lightweight process."* It is **not wrong**, but it is **not deep enough**.

A stronger understanding compares them by **storage, execution, memory, isolation, and sharing**. Do not just memorize definitions. Ask of each one:

- What does it **own**?
- Where does it **live**?
- How does it **execute**?
- How much does it **share** with others?

**Where this helps later:** scheduling, address-space isolation, concurrency, multithreading, backend worker design, browser architecture, and debugging high CPU usage or crashes.

---

## Program

A program is a **passive executable file** on disk. It holds what is needed to run the software, but it is **not running by itself**. Until the OS starts it, it is only a stored file.

![What a program file has and what it lacks](./01-program-file.svg)

It can contain **executable instructions, data, bytes, static data, and executable metadata**.

### Characteristics

- **Stored on disk**.
- **Not executed by itself**.
- **No runtime memory** of its own.
- **No execution path**.
- Its purpose is to **store** instructions, metadata, and related data.

### Examples

All of these are stored on disk and become running processes when executed:

- `/bin/ls`
- `chrome.exe`
- A compiled binary
- The Python interpreter
- Java JAR or class files

**Tip:** JAR and class files are run by the **JVM**, so the running process is the JVM. In the same way, a Python script runs inside the **interpreter's** process.

---

## Process

A process is a **running instance of a program**. A better definition: an **OS-managed execution container** for a running program.

When a program starts, the OS creates a process around it. This gives the OS one manageable unit for **execution, scheduling, protection, resource tracking, and cleanup**.

![A process as an OS-managed container](./02-process-container.svg)

### What a Process Contains

| Part | What it is |
| :-- | :-- |
| **PID** | Unique Process ID |
| **Address space** | The memory range the process can use |
| **Code** | Instructions to execute |
| **Data** | Global and static variables |
| **Heap** | Memory allocated while running |
| **Stack** | Function calls and local variables |
| **Open files** | Files the process is using |
| **CPU registers** | Current CPU values (kept per thread) |
| **Credentials** | The user and access rights it runs with |
| **Scheduling state** | Its current state, such as running, ready, or waiting |

A process **exists in memory while it is running**, because execution needs fast access to code, data, and execution state.

**Tip:** With **virtual memory**, not all of it has to be in RAM. Only the parts in use need to be there.

### One Program, Many Processes

The same program can create **many processes**.

**Example:** Opening several terminal windows can create several process instances of the same terminal program, each working **independently**.

---

## Thread

A thread is a **sequence of execution inside a process**. A process needs **at least one thread** to actually execute.

It is **lightweight** because it does not create a completely separate execution environment. It uses the process's memory and resources, and keeps only some execution state private.

![What threads share and what each one owns](./03-thread-shared-vs-private.svg)

| Shared by all threads in the process | Private to each thread |
| :-- | :-- |
| Code | Stack |
| Heap | Program counter |
| Global variables | CPU registers |
| Open files | Thread ID (TID) |
| The process's address space | |

- **Sharing** lets threads communicate and cooperate efficiently.
- **Private state** lets each thread execute independently.

**Analogy:** Cooks share one kitchen and its ingredients, but each has their own task list and current step.

> **Remember:** A thread **shares the process address space**, but has its **own stack and CPU state**.

---

## Core Comparison

![Where a program, process, and thread live](./04-where-each-lives.svg)

| | Program | Process | Thread |
| :-- | :-- | :-- | :-- |
| **Storage** | On disk as code, data, and files | In memory while running | Inside a process, so also in memory |
| **Execution** | Not executed by itself | Actively executing as a running program instance | Actively executing as part of a process |
| **Memory** | No runtime memory of its own | Own address space and memory | Uses the process's memory; own stack and CPU state |
| **Isolation** | Not applicable (not running) | Isolated from other processes | Not isolated from other threads in the same process |
| **Sharing** | Not applicable (passive file) | Limited sharing with other processes | Shares its process's memory and resources |

---

## Process vs. Thread From First Principles

- A **process** is a **separate execution environment** with its own memory and resources. Useful when **isolation** matters.
- A **thread** is a **lightweight execution path** inside a process. It shares that process's memory and resources, so **communication is faster**.

![Processes isolate better, threads share faster](./05-isolate-vs-share.svg)

### Why Processes Are Needed

- **Isolation** matters.
- **Crash containment** matters.
- A **security boundary** matters.
- A **separate lifecycle** is useful.
- Memory bugs should **not directly corrupt** another process.

**Example:** Five terminal instances are running, each managed as an independent process. If one crashes, the others do not need to crash with it.

Processes can still communicate, but in a **controlled and limited** way, through **IPC** (inter-process communication).

### Why Threads Are Needed

- Tasks need **shared memory**.
- Communication should be **fast**.
- The work belongs to **one application**.
- One task can **wait while another continues**.
- **Multi-core parallel work** may be possible.

**Example:** A process with many tasks can create multiple threads. If one thread is waiting for the network, other threads in the same process may continue.

### The Trade-Off

Sharing makes communication easy, but it also makes these problems easier to cause:

| Problem | Simple meaning |
| :-- | :-- |
| **Race condition** | The result depends on which thread gets there first |
| **Deadlock** | Threads wait for each other forever |
| **Memory corruption** | One thread damages data that others use |

> **Remember:** Processes **isolate better**. Threads **share faster**.

---

## Memory View: Two Processes vs. Two Threads

This is one of the clearest ways to see the difference.

![Memory of two processes vs. two threads](./06-memory-view.svg)

| | Two processes (P1, P2) | Two threads in one process |
| :-- | :-- | :-- |
| **Address space** | Separate | Same |
| **Heap** | Separate | Same |
| **Global variables** | Separate | Same |
| **Stack** | Separate | Each thread has its own |
| **Registers, program counter** | Separate | Each thread has its own |
| **Open files and normal resources** | Separate | Same |
| **Communication** | Through IPC | Faster, through shared variables |
| **Default result** | Stronger isolation | Higher risk of shared-memory bugs |
| **Analogy** | Two houses | Two people in one house |

- Each process's layout may contain **code, global or static variables, heap, stack, and kernel (OS) space**.
- The **user-space** parts are separate for each process. The **kernel itself is shared**, but it keeps **separate records** for each process.
- **IPC mechanisms:** pipes, sockets, files, signals, and shared memory.

> **Remember:** Processes are **isolated by default**. Threads **share by default**.

---

## Real-System Examples

Choosing between processes and threads is a **design decision**. It depends on whether the system needs **isolation, safety, independent lifecycles, shared memory, lower overhead, or same-application concurrency**.

![Browser, backend server, and text editor](./07-real-systems.svg)

### 1. Browser: Many Processes

A modern browser typically splits its work across a **main** process, **renderer** processes, a **GPU** process, a **network** process, and **extension** processes.

This can **isolate crashes** and **improve security**. If an extension crashes, the failure can stay limited instead of bringing down the whole browser.

### 2. Backend Server: A Mix

Which ones it uses depends on the **workload**:

| Choice | Helps with |
| :-- | :-- |
| **Worker processes** | Isolation, restartability, and multi-core use |
| **Threads** | Shared memory and concurrent request handling |
| **Event loop** | Many I/O-bound connections |

### 3. Text Editor: One Process, Many Threads

A text editor may run as one process with several threads:

| Thread | Job |
| :-- | :-- |
| **UI thread** | Handles user interactions and updates the interface |
| **Indexing thread** | Indexes files or content in the background for faster search and navigation |
| **File watcher** | Monitors files for external changes and updates the editor when needed |
| **Plugin work** | Runs plugin tasks without blocking the main application thread |

---

## Real-Life Example: A Restaurant

You own a pasta restaurant with two branches. Both cook from the **same recipe book**.

![A restaurant as program, processes, and threads](./08-restaurant-example.svg)

1. **The recipe book sits on a shelf.** Nobody gets fed by a book. This is the **program**.
2. **You open Kitchen A and start cooking from it.** It has its own space, fridge, and equipment. This is a **process**.
3. **You open Kitchen B with the same recipe.** One program, now **two processes**.
4. **Two cooks work in Kitchen A.** One boils pasta while the other makes sauce. These are **threads**.

| In the restaurant | In the computer |
| :-- | :-- |
| Recipe book on the shelf | Program on disk |
| A working kitchen | Process |
| A cook | Thread |
| Kitchen's own space | Address space |
| Shared counter and fridge | Heap, global variables, and open files |
| Each cook's own notepad | Stack |
| The step a cook is on | Program counter |
| Phone call between kitchens | IPC |
| Restaurant manager | Operating system |

**Now see why the differences matter:**

- **Isolation:** A fire closes Kitchen A, but Kitchen B keeps serving. One process crashes, the other survives.
- **Weak isolation between threads:** The same fire stops **both cooks** in Kitchen A. A crash in one thread can bring down its whole process.
- **Fast sharing:** Cook 1 puts pasta on the counter and Cook 2 takes it at once. Kitchen B would need a phone call.
- **One waits, one continues:** While Cook 1 waits for water to boil, Cook 2 keeps making sauce.
- **Race condition:** Both cooks see one egg left and both plan to use it. One of them gets a surprise.
- **Deadlock:** Cook 1 holds the pan and waits for the knife. Cook 2 holds the knife and waits for the pan. Nobody moves.
- **Cost:** Hiring another cook is cheaper than building another kitchen. Threads are **lighter** than processes.

> **Remember:** Need safety? Open **another kitchen**. Need quick teamwork? Add **another cook**.

---

## When to Use Which?

They solve **different design problems**. One is not always better than the other.

| Use processes when | Use threads when |
| :-- | :-- |
| **Safety** matters | **Shared memory** is useful |
| **Isolation** matters | **Low overhead** matters |
| **Independent lifecycle** matters | **Same-app concurrency** matters |

> **Remember:** Processes **isolate and protect**. Threads **share and perform**.

---

## Summary

- A **program** is a passive executable file on disk.
- A **process** is an OS-managed execution container for a running program.
- A **thread** is an execution path inside a process.
- A process has its **own address space and memory**.
- A thread **shares the process address space** but owns its **stack, registers, program counter, and thread ID**.
- Processes give **stronger isolation** by default.
- Threads give **faster sharing** by default.
- The right choice depends on **safety, isolation, lifecycle, shared memory, overhead, and concurrency** needs.

> **Core idea:** A program is stored. A process is running. A thread is executing inside a process.
