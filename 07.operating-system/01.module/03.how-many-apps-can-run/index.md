# How Many Apps Can Run at the Same Time?

> **Big idea:** There is **no fixed number**. It is dynamic and depends on CPU cores, RAM, storage speed, network load, scheduling policy, process and thread count, and how heavy the apps are.

---

## Open vs. Running: Not the Same Thing

The OS sees the system in layers. Each layer is smaller than the one above it:

![Open apps vs. running threads](./01-open-vs-running.svg)

- A **thread** is the basic unit of CPU execution. Every process needs at least one (the main thread).
- How many threads execute **at the exact same instant** depends on the number of **CPU cores**.
- The **scheduler** decides which thread gets the CPU and when. That is how the OS creates multitasking.

> **Remember:** *Open* is not the same as *executing on the CPU right now*.

---

## Single-Core: Multitasking by Fast Switching

**Rule:** On one core, only **one thread runs at one exact instant**.

It still feels like many apps run together because the OS switches between them very quickly. This is called **time sharing**.

![Single-core time sharing](./02-single-core-time-sharing.svg)

**Example:**

- App A is waiting for you to type. Keeping the CPU on it is wasteful.
- So the OS gives the CPU to App B.
- When you press a key, App A becomes **ready** again and gets CPU time when the scheduler picks it.

> On one core, multitasking is mostly **fast switching**.

---

## Multi-Core: True Parallel Execution

On multiple cores, multiple threads truly run **at the same instant**.

![Multi-core execution](./03-multi-core.svg)

- Dual-core: about **2** threads at once. Eight-core: about **8** at once.
- This does **not** mean an 8-core CPU can only have 8 apps open. Open apps can far exceed core count.
- Most apps are simply **waiting** for an event:
  - user input
  - disk operation
  - network response
  - timer
  - lock (synchronization)
  - other system events

While an app waits, the OS gives the CPU to someone else.

> **Cores** decide physical parallel execution. **The OS** decides who gets the cores.

---

## Thread States: Running, Runnable, Waiting

| State | Meaning | Analogy |
| :-- | :-- | :-- |
| **Running** | Executing on the CPU right now | Customer being served at the counter |
| **Runnable / Ready** | Ready to run, waiting for CPU time | Customer standing in the queue |
| **Blocked / Waiting** | Cannot run until some event happens | Customer waiting for food to be cooked |

![Thread states: ready, running, waiting](./04-thread-states.svg)

**Waiting examples:**

- Browser waits for the **network**.
- Terminal waits for **keyboard input**.
- Database waits for the **disk**.
- An app waits for a **timer**.

When the event completes (I/O finishes, key pressed, timer fires), the thread moves back to **ready**.

> Most of the time, most open apps are **waiting**, not using the CPU.

---

## What This Means for Open Apps

![How many open apps really use the CPU](./05-open-vs-running-count.svg)

- Many processes are **open**.
- Few are **runnable**.
- Only **one per CPU core** is **running** at a time.
- Many are **waiting** for something.

---

## What Decides the Practical Limit?

| Factor | Effect |
| :-- | :-- |
| **CPU cores** | More cores = more threads run at once, so waiting work gets CPU faster. 8 cores = about 8 threads at once. |
| **RAM size** | More RAM = more apps stay in memory = smoother switching. |
| **Disk / SSD speed** | Faster storage = less I/O waiting = threads become runnable sooner. |
| **Process and thread count** | More of them = more work for the OS to track, schedule, and coordinate. |
| **Open file limits** | Cap how many files apps can keep open; can stop processes from working. |
| **Network load** | Heavy network use adds latency; the system can feel slow even if CPU is fine. |
| **Scheduling policy** | Decides who gets the CPU and for how long; a good policy keeps many apps responsive. |
| **Container / cgroup limits** | Cap CPU, memory, and other resources for a process or group. |
| **App heaviness** | Heavy apps eat more CPU, RAM, disk, and I/O. A few heavy apps can hurt more than many light ones. |

---

## Too Many Heavy Apps: What Goes Wrong?

![What happens with too many heavy apps](./06-too-many-heavy-apps.svg)

This is why there is no universal number. One machine may slow down at a small workload; another may handle much more.

---

## Real-World Examples

### 1. Music While Coding

| Component | What it is doing |
| :-- | :-- |
| Editor and compiler | Using the **CPU** |
| Music player | Playing through the **audio device** |
| Terminal | **Waiting** for input |

It feels simultaneous, but the OS is deciding who runs, who waits, and when to switch.

### 2. Web Server and 3. Browser with 30 Tabs

![Web server and browser examples](./07-real-examples.svg)

- **Web server:** a few requests run on the CPU; many wait for the database, network, or disk.
- **Browser:** 1 or 2 tabs actively use the CPU (e.g., a playing video); the rest wait for network, input, or timers.

> OS multitasking = a mix of **execution + waiting + fast switching**.

---

## Tools to Observe Multitasking (Linux)

| Command | What it shows |
| :-- | :-- |
| `top` / `htop` | Live CPU, memory, and running processes |
| `ps -o pid,stat,comm` | Process ID, state, and command |
| `uptime` | System uptime and load average |
| `cat /proc/loadavg` | Current load averages |
| `vmstat` | CPU, memory, paging, and I/O statistics |
| `pidstat` | Per-process resource usage over time |

**Quick tip:** In `ps` output, the `STAT` column shows state: `R` = running/runnable, `S` = sleeping (waiting), `D` = waiting on disk I/O.

> A slow system does **not** always mean the CPU is full. The cause could be low memory, slow disk, network delay, lock contention, or high I/O wait.
>
> **Approach:** Observe -> Measure -> Find root cause -> Fix.

---

## Concurrency vs. Parallelism

![Concurrency vs. parallelism](./08-concurrency-vs-parallelism.svg)

| | Concurrency | Parallelism |
| :-- | :-- | :-- |
| Meaning | Multiple tasks **in progress** during the same period | Multiple tasks **executing** at the exact same instant |
| Needs | Even one core (via switching) | Multiple execution slots (cores) |
| Analogy | One cook handling 3 dishes by switching | Three cooks, each making one dish |

> Multi-core gives **concurrency + possible parallelism**.

---

## Interview Questions

**Q1. If a CPU has 8 cores, can only 8 apps run?**
No. Many apps can be open, waiting, or sleeping. Only about 8 threads execute at the exact same instant.

**Q2. Why does the system slow down with many apps?**
CPU, RAM, disk, network, and I/O are all limited. If **any one** becomes the bottleneck, the system feels slow, even if the others are underused.

**Q3. Is every background app using the CPU?**
No. Most are sleeping or waiting for input, network, disk, timers, or events. When the event completes, they become runnable and later get CPU time.

---

## Summary

- No fixed number of apps can run at once; it is **dynamic**.
- Many apps can be **open**, many processes can **exist**, many threads can be **ready or waiting**.
- Only a **limited number of threads** execute at the exact same instant (one per core).
- **Single-core** multitasking = fast switching.
- **Multi-core** = true parallel execution across cores.
- Most open apps are **not** constantly using the CPU.

> **Core idea:** The OS creates multitasking through **scheduling**. It decides **who runs, who waits, and when to switch**, so users feel many apps are running together.
