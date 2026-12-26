# Process State vs. PCB: What Is Happening Now, and What the OS Remembers

> 🎯 **Big idea:** Many processes exist, but there are only a few CPU cores. **Process state** tells what is happening to a process **right now**. The **PCB** (Process Control Block) stores what the OS must **remember** to manage it over time.

---

## 🤔 Why Process States and PCB Exist

A system may have 10, 15, 25, 50, or even 100 processes present together. That does **not** mean all of them are using the CPU.

**Example:** With **8 cores**, only about 8 threads execute at the exact same instant. Every other process is ready, waiting, stopped, or finished.

💡 **Tip:** CPU cores really run **threads**. This note says "process" for simplicity, which is exact for a process with one thread.

### Why the OS Needs Process State

A process state is the **current condition** of a process. It helps the OS decide how to manage and schedule it. A process may be:

- 🏃 **Running** on the CPU.
- 🙋 **Ready**, but waiting for the CPU.
- ⏳ **Waiting** for something: disk, network, keyboard input, a timer, a lock, a child process, or a signal.
- ⏸️ **Stopped** by a signal or a debugger.
- 🧟 **Finished, but not fully cleaned up.** The OS still keeps some information about it until cleanup is complete.

### Why the OS Needs a PCB

The PCB is the **kernel-side record** of everything needed to manage a process: identity, scheduling, execution, memory, resources, and cleanup.

![Why process states and PCB exist](./01-why-state-and-pcb.svg)

> 📌 **Remember:** State tells the **current condition**. PCB stores **what the OS must remember**.

---

## ⚙️ Basic Process States

A process moves through different states during its life. The state tells the OS whether it can run, should wait, should be scheduled, or should be cleaned up.

| State | Meaning | What the OS does |
| :-- | :-- | :-- |
| ✨ **New** | Being created. Not executing yet. | Gives it a unique **PID**, allocates memory, sets up resources, and prepares scheduling data |
| 🙋 **Ready** | Can run, but has no CPU right now | Keeps it in the **ready queue** until the scheduler gives it CPU time |
| 🏃 **Running** | Executing on a CPU core | Runs its main thread. Every process needs at least this one thread. |
| ⏳ **Waiting / Blocked** | Cannot run until an event happens | Takes it off the CPU and gives the CPU to another process |
| 🛑 **Terminated** | Finished, or was killed | Starts cleanup |

### Ready vs. Waiting

This is the most common confusion for beginners.

| | 🙋 Ready | ⏳ Waiting / Blocked |
| :-- | :-- | :-- |
| **Needs** | The **CPU** | An **event** |
| **If a core is free now** | Runs immediately | Still cannot run |
| **Analogy** | Standing in the queue at a counter | Waiting for your food to be cooked |

🌍 **Example:** A process waits for a **10-second timer**. It needs no CPU during those 10 seconds. When the timer completes, it goes back to **ready** and waits for the CPU again.

---

## 🪜 State Flow and Transitions

A process begins as **new**. Once its PID, memory, resources, and other metadata are set up, it becomes **ready**. The scheduler then picks it, and it becomes **running**.

![How a process moves between states](./02-state-flow.svg)

| Transition | Why it happens |
| :-- | :-- |
| **New -> Ready** | The process is created and can now wait for the CPU |
| **Ready -> Running** | The scheduler chooses it |
| **Running -> Terminated** | It exits or is killed |
| **Running -> Waiting** | It requests I/O or waits for an event |
| **Waiting -> Ready** | The event completes |
| **Running -> Ready** | Its time slice ends, or the scheduler deschedules it |

> 📌 **Remember:** A waiting process goes back to **ready**, not straight to running.

### Time Slice and Descheduling

A process does not always run until it finishes. When its **time slice** ends, the scheduler can move it back to ready. This **rotates** CPU time among processes.

**Example:** On a dual-core system, P1 and P2 run for some time. Then they move back to ready, and P3 and P4 run.

![Two cores sharing time between four processes](./03-time-slices.svg)

The switching is so fast that the user feels all of them are making progress together.

### CPU-Bound vs. I/O-Bound

| Type | How it moves | Example |
| :-- | :-- | :-- |
| ⚡ **CPU-bound** | Mostly ready <-> running | Compressing a video |
| 💾 **I/O-bound** | Running -> waiting -> ready -> running, often | Copying files, web requests |

This is why many open processes are **not** always using the CPU.

---

## 🖥️ Linux States, Zombie, and Stopped

Linux shows process states as **letters**. You see them in tools like `ps`.

| Letter | Meaning |
| :-- | :-- |
| `R` | Running **or** runnable |
| `S` | Interruptible sleep |
| `D` | Uninterruptible sleep, often kernel or disk I/O wait |
| `T` | Stopped |
| `t` | Tracing stop (paused by a debugger) |
| `Z` | Zombie |
| `I` | Idle kernel thread |

### The Trap About R

`R` does **not** always mean the process is on the CPU. It can also be **runnable**: ready to run and waiting for CPU time.

![R means running or runnable](./04-r-has-two-meanings.svg)

### Interruptible vs. Uninterruptible Sleep

| | `S` Interruptible | `D` Uninterruptible |
| :-- | :-- | :-- |
| **Waiting for** | An event, such as input or a timer | Usually kernel or disk I/O |
| **If a signal arrives** | It can **end the sleep early** | It is **not acted on until the wait ends**, usually not even `SIGKILL` |

### Zombie Process

A zombie is a **terminated child process** whose **parent has not collected its exit status** yet.

- It is **not running** and uses **no CPU**.
- It keeps only its **PID, exit status, and minimal accounting information**.
- It is **dead, but not reaped**. Reaping means the parent collects the exit status with `wait()`.

**How it goes away:** The parent collects the status. Or the parent exits, and the system's **init process** (PID 1) collects it. Killing the zombie itself does nothing, because it is already dead.

### Stopped Process

A stopped process is **explicitly paused**. It can be resumed with **`SIGCONT`**.

| Paused by | Detail |
| :-- | :-- |
| **Ctrl+Z** | Sends `SIGTSTP`. A program **can** catch it. |
| **`SIGSTOP`** | **Cannot** be caught or ignored |
| **Debugger** | Pauses the process to inspect it |

![Zombie vs. stopped](./05-zombie-vs-stopped.svg)

### Quick Look With `ps`

```bash
ps -o pid,ppid,state,comm
```

This shows the process ID, parent process ID, state, and command.

- 🧟 **Zombie (`Z`)** = dead but not reaped.
- ⏸️ **Stopped (`T` / `t`)** = paused.
- ⏳ **Blocked or sleeping (`S` / `D`)** = waiting for an event.

⚠️ **On macOS:** The same command works, but some letters differ:

| Letter | Meaning on macOS (from `man ps`) |
| :-- | :-- |
| `R`, `T`, `Z` | Runnable, stopped, zombie |
| `S` | Sleeping for **less** than about 20 seconds |
| `I` | Idle: sleeping for **more** than about 20 seconds (in Linux, `I` is an idle kernel thread) |
| `U` | Uninterruptible wait (Linux uses `D`) |

Extra characters may follow the first letter. For example, `S+` means sleeping, in the **foreground** of its terminal.

---

## 📋 PCB: What the OS Stores

The PCB is the process's **kernel-side record**. The OS keeps **one PCB for every process**: ten processes, ten separate PCBs.

It stores more than the state. It holds the minimum information needed to **pause, resume, schedule, observe, and clean up** a process.

![What a PCB stores](./06-what-pcb-stores.svg)

| Part | Why the OS needs it | What it includes |
| :-- | :-- | :-- |
| 🪪 **Identity** | To identify the process, and the user or group it runs under | PID, parent PID (PPID), process group or session, user ID (UID), group ID (GID) |
| ⚡ **Execution state** | To pause it and later resume it correctly | Process state, program counter, CPU registers, stack pointer |
| 📅 **Scheduling** | To decide who runs next, manage CPU time, and track how it has been scheduled | Priority, CPU usage, scheduling policy or class, run-queue links |
| 🧠 **Memory and resources** | To manage its memory and track what it owns or uses | Address-space metadata, memory mappings, page-table information, open files, sockets, current directory, I/O status, signals, resource limits |

💡 **Tip:** In Linux, the PCB is the kernel's **`task_struct`**. Each thread has its own, because the CPU state (program counter, registers, stack pointer) is kept **per thread**. Threads of one process point to the same memory and open files.

---

## 🔄 Context Switch

A **context switch** happens when a CPU core stops executing one process and starts executing another. The **PCB makes this possible**.

Say Process A is running and Process B is ready:

1. **Process A** is running.
2. A **timer interrupt** or a **blocking event** occurs.
3. The OS **saves** A's CPU state in **PCB (A)**.
4. The OS **chooses** Process B.
5. The OS **restores** B's saved CPU state from **PCB (B)**.
6. The CPU **continues** Process B from where it stopped.

![Context switch from Process A to Process B](./07-context-switch.svg)

💡 **Tip:** After a timer interrupt, A goes to **ready**. After a blocking event, A goes to **waiting**.

### What Must Be Saved

| Value | What it tells | Like reading a book |
| :-- | :-- | :-- |
| 🪜 **Program counter (PC)** | Which instruction to execute next | The line you will read next |
| 🔢 **Registers** | Current working values and intermediate data | The facts in your head right now |
| 🥞 **Stack pointer (SP)** | The function-call position and stack frame | Which chapter and section you are inside |

Without these values, the OS would not know how to resume a process correctly.

> 📌 **Remember:** **Save** A. **Choose** B. **Restore** B. Continue.

---

## 🎟️ OS Queues and Lists

The OS tracks processes in queues and lists. They are **kernel data structures**, stored in kernel memory.

| Queue or list | What it holds |
| :-- | :-- |
| 🙋 **Ready queue** | Processes ready to run, waiting for CPU time |
| ⏳ **Wait queue** | Processes waiting for an event, such as I/O completion, a lock, or a signal |
| 🖨️ **Device queue** | Processes waiting for a specific device to finish an operation |
| 👶 **Child list** | Parent-child relationships, used for process management |

---

## 🌍 Real-Life Example: A Clinic

A clinic has **two doctors** and many patients. Each patient's **visit** is a process. Each doctor is a CPU core.

![A clinic as process states, PCB, and context switch](./08-clinic-example.svg)

Maya is at the clinic for her own visit. While there, she also books a visit for her son, Leo.

1. **Leo signs in.** The desk gives him a token number and opens a file. This is **new**.
2. **He sits in the queue.** He could be seen right now if a doctor were free. This is **ready**.
3. **His token is called.** He is with a doctor. This is **running**.
4. **His 10 minutes end.** The doctor writes notes in his file and sees the next patient. Leo returns to the queue. This is a **time slice** ending and a **context switch**.
5. **In his next turn, he needs a blood test.** He goes to the lab, and the doctor sees someone else. This is **waiting**.
6. **The result arrives.** Leo goes back to the **queue**, not straight to the doctor.
7. **The visit ends.** This is **terminated**. Until Maya collects the final report, the desk still keeps his token and result. This is a **zombie**.

| In the computer | In the clinic |
| :-- | :-- |
| ⚡ **CPU core** | A doctor |
| ⚙️ **Process** | One patient's visit |
| 👶 **Parent and child process** | Maya's visit, and Leo's visit that she booked |
| 🪪 **PID** | Token number |
| 📋 **PCB** | The patient file: token, status, next step, readings so far |
| 📅 **Scheduler** | The front desk calling the next token |
| ✨ **New** | Signing in. The token and file are being made. |
| 🙋 **Ready** | In the queue. Needs only a doctor. |
| 🏃 **Running** | With a doctor |
| ⏳ **Waiting** | At the lab. A free doctor cannot help until the result is in. |
| ⏸️ **Stopped** | On hold. Not called, even if a doctor is free, until the desk says "resume" (`SIGCONT`). |
| 🛑 **Terminated** | The visit is over |
| 🧟 **Zombie** | The visit is over, but the report is not collected. It takes no doctor's time. |
| 🔄 **Context switch** | Write in A's file, call B, read B's file, carry on |

**Now see why the details matter:**

- **Ready vs. waiting:** A third doctor makes the **queue** move faster. It does not make the **lab** faster. More cores help ready processes, not waiting ones.
- **Interruptible vs. uninterruptible:** In the lab's waiting area, you can be called away. In the middle of a scan, nobody can call you out until it ends.
- **Zombie:** Cancelling a visit that is already over changes nothing. Maya must collect the report. If she goes home without it, the clinic manager collects it, like the **init process**.
- **PCB:** Either doctor can continue Leo's visit, because everything needed is in the file.

⚠️ **Where the story stops:** A real doctor may remember Leo. A CPU core's registers are **reused** by the next process, so the OS must save their values first.

> 📌 **Remember:** The **status** says where the patient is now. The **file** lets any doctor carry on.

---

## 📝 Summary

- **Process state** and **PCB** work together to help the OS manage execution correctly.
- **Process state** = what is happening to the process right now.
- **PCB** = what the OS must remember about the process.
- **Ready** = needs the CPU.
- **Waiting / blocked** = needs an event.
- **Running** = executing on a CPU core.
- **Zombie** = dead but not reaped.
- **Stopped** = paused.
- The PCB stores **identity, execution state, scheduling data, memory information, and resources**.
- **Context switching** works because the OS saves and restores process state through PCB records.

> 🎯 **Core idea:** State says **where a process is now**. PCB lets the OS **pause it and bring it back** correctly.
