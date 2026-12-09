# Operating System as a Resource Manager

> **Big idea:** The OS is the central coordinator that gives applications safe access to limited hardware resources.

---

## Why Resource Management Is Needed

```text
Browser ─┐
Editor ──┼──► CPU, Memory, Storage, Devices, Network
Database─┤
Music ───┘
            ▲
            │
     Operating System
     decides allocation
```

Many applications run together and compete for the same resources:

- CPU
- Memory
- Storage
- Files
- Network
- I/O devices

| Problem | OS solution |
| :-- | :-- |
| Limited hardware | Allocate resources efficiently |
| Too much CPU use | Schedule tasks fairly |
| Unsafe memory access | Provide virtual memory and protection |
| Uncontrolled files/devices | Check permissions and use drivers |
| Hardware complexity | Provide simple abstractions |

> [!NOTE]
> The OS also acts as a **guard**. It ensures one application cannot freely interfere with another application or restricted hardware.

![Hardware resources managed by an operating system](https://static.takeuforward.org/content/1785919352_oFfoaCTs.webp)

---

## CPU Management

A **process** is a running program.

**Example:** Chrome and WhatsApp become processes when they run.

Many processes may be ready, but the CPU can execute only limited work at a given time.

```text
Ready processes
    │
    ▼
┌─────────────┐
│ Scheduler   │──► Who runs?
└─────────────┘──► How long?
    │
    ▼
     CPU
```

The OS **scheduler** decides:

- Which process runs now
- Which process waits
- How long each process runs
- Which process gets priority
- How to keep the system responsive

> [!TIP]
> CPU management answers: **“Who gets to execute?”**

---

## Thread and CPU Cores

A **thread** is a path of execution inside a process.

**Example:** A Chrome thread can render a page while another thread downloads data.

### Single-Core CPU

A single-core CPU executes one thread at a given instant.

```text
T1: Chrome ──┐
             ├── Fast switching
T2: WhatsApp ─┘

T1 ──► T2 ──► T1 ──► T2
```

The OS switches quickly between threads. This creates the illusion that applications run simultaneously.

### Multi-Core CPU

Multiple cores can execute multiple threads truly at the same time.

```text
Core 1: Chrome thread
Core 2: WhatsApp thread
Core 3: Database thread
Core 4: Video-call thread
```

The OS still decides thread placement and fairness. If more threads exist than cores, some threads wait.

![CPU, process, thread, and core resource management](https://static.takeuforward.org/content/1785919330_7nToUT-i.webp)

---

## Memory Management

RAM stores running code and data. The OS decides where each process lives safely.

### Virtual Memory

**Virtual memory** gives every process its own private-looking address space.

```text
Process A: 0 ────────────── 1000
Process B: 0 ────────────── 1000
Process C: 0 ────────────── 1000
              │
              ▼
         OS memory map
              │
              ▼
Real RAM: different physical locations
```

> [!IMPORTANT]
> Virtual addresses are not always real physical addresses. The OS maps them behind the scenes.

Virtual memory provides:

- Process isolation
- Memory protection
- Efficient allocation and deallocation
- Memory loading on demand

> [!TIP]
> Memory management answers: **“Where does each program live safely?”**

---

## File Management

A **file** is named persistent data.

The OS organizes files and controls who can access them.

| File detail | Meaning |
| :-- | :-- |
| Name and path | Finds the file |
| Directory | Groups files |
| Metadata | Size, owner, timestamps |
| Permissions | Read, write, or execute rules |
| File descriptor | Handle used by an open process |
| Cache | Temporary data for faster access |

### Example: Open `notes.txt`

```text
Program
  │ open("notes.txt")
  ▼
Operating System
  │ checks permission
  │ finds metadata
  │ creates open-file entry
  ▼
File Descriptor
```

If the file is missing or access is denied, the OS returns an error.

> [!TIP]
> File management answers: **“How do programs store and find data safely?”**

---

## Device Management

Applications should not directly control hardware.

```text
Application
     │
     ▼
Operating System
     │
     ├── Keyboard
     ├── Mouse
     ├── Camera
     ├── Microphone
     ├── Disk / SSD
     ├── Printer
     ├── GPU
     └── Network card
```

| Mechanism | Purpose |
| :-- | :-- |
| Driver | Understands and controls a device |
| Interrupt | Alerts the OS about a device event |
| DMA | Transfers data efficiently without repeated CPU work |
| Buffer | Holds temporary I/O data |

### Device I/O Flow

```text
Application request
        │
        ▼
    OS chooses driver
        │
        ▼
    Driver talks to device
        │
        ▼
Device action and result
        │
        ▼
    Application
```

> [!TIP]
> Device management answers: **“How do programs use hardware without knowing hardware details?”**

---

## System Calls: The Controlled Gate

A **system call** is an application's controlled request to the kernel.

| Common system call request | Example |
| :-- | :-- |
| Create process | Start an application |
| Allocate memory | Reserve memory for data |
| Open file | Read `notes.txt` |
| Read or write | Process file data |
| Use socket | Send network data |
| Use device | Capture camera or microphone input |

```text
1. Application needs a resource
2. Application makes a system call
3. Kernel validates permissions and parameters
4. Kernel performs the controlled action
5. Kernel returns the result
```

> [!IMPORTANT]
> System calls prevent unsafe direct hardware access. They allow sharing, protection, and controlled privileged operations.

![Applications request controlled services through the operating system](https://static.takeuforward.org/content/1785136068_RPeNlOYz.webp)

---

## Real Example: Video Call

A single video call uses several OS managers together.

| Resource | Video-call task |
| :-- | :-- |
| CPU | Run the browser, process audio, and encode video |
| Memory | Store frames, scripts, and temporary buffers |
| Files | Use profile data, cache, and certificates |
| Devices | Camera captures video and microphone captures audio |
| Network | Network card sends and receives data |

```text
Camera -> Microphone -> CPU -> Memory -> Network
                         │
                         ▼
Speaker <- Screen <- CPU <- Memory <- Network
```

---

## Resources Work Together

```text
Database Request
     │
     ├── CPU: run query logic
     ├── Memory: hold buffers and indexes
     ├── Files: store table data
     ├── Disk / SSD: perform I/O
     └── Scheduler: control timing
```

The OS coordinates all these resources. They should not be viewed as completely isolated managers.

> [!IMPORTANT]
> The operating system is **one coordinator across many resources**, not several independent managers.

---

## Practical Linux Observation Tools

| Tool | What it shows |
| :-- | :-- |
| `top` / `htop` | CPU usage and running processes |
| `ps` | Process list |
| `free` | Memory usage |
| `vmstat` | CPU, memory, and I/O activity |
| `df` | File-system space |
| `lsof` | Open files |
| `/proc` | Kernel and process information |
| `dmesg` | Kernel and device messages |

---

## Common Confusion

| Wrong idea | Correct idea |
| :-- | :-- |
| CPU, memory, files, and devices are isolated | They are coordinated by one operating system |
| Applications control hardware directly | Applications request services through system calls |
| One user action uses only one resource | Real actions use several resources together |

---

## Summary

The operating system acts as a **resource manager**:

- **CPU:** Decides who executes.
- **Memory:** Decides where programs live safely.
- **Files:** Controls how data is stored and found.
- **Devices:** Provides safe hardware access.
- **System calls:** Form the controlled gate to the kernel.

Real actions such as video calls and database requests use several managers together. The OS coordinates them through safe abstractions instead of allowing applications to control hardware directly.