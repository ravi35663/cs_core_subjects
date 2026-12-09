# What Happens When an App Opens?

> **Big idea:** An app icon opens a **sequence of OS-managed steps**. It is not one instant action.

---

## The Overall Journey

```text
User opens app
       |
       v
Launcher or shell
       |
       v
Operating system
       |
       +-- Finds executable
       +-- Creates process
       +-- Prepares memory
       +-- Loads libraries
       +-- Sets resources
       +-- Places process in ready queue
       |
       v
Scheduler gives CPU time
       |
       v
Application runs
```

![What happens when we open an app](./image.png)

**Final mental model:**

> Opening an app turns a **passive program stored on disk** into a **running process that uses CPU and OS services**.

---

## Program vs. Process

| Program | Process |
| :-- | :-- |
| Passive file stored on disk | Active running instance |
| Contains executable code and metadata | Has memory, state, PID, open files, and permissions |
| Not running yet | Currently running or managed by the OS |

### Program

A program is the **recipe**:

- Chrome executable
- WhatsApp executable
- `chrome.exe` or a platform-specific executable

### Process

A process is the **cooking happening right now**:

- Has a process ID
- Has memory
- Has open files
- Has permissions
- Has a process state
- Uses CPU time

![Program versus process](./image%20copy.png)

---

## Launch Flow

Opening an app includes the following OS-managed steps.

### 1. User Action

The user:

- Clicks an icon
- Double-taps an app
- Types a command

The intent is to start one particular application.

### 2. Launcher or Shell Requests the OS

The launcher or shell receives the request and asks the OS to start the application.

> [!NOTE]
> Unix-like systems commonly use `fork()` and `exec()` internally. Other systems use different APIs, but the same broad idea applies.

![Click to process: user action and shell](./image%20copy%202.png)

### 3. The OS Finds the Executable

The OS searches storage and verifies:

- The executable exists
- It is a valid executable
- It has execute permission
- Required metadata is available

> [!IMPORTANT]
> The OS validates the program before creating the process.

### 4. The OS Creates a Process

The process typically receives:

- Process ID
- Process state
- User and group credentials
- Resource tracking information
- A kernel data structure entry

Creating the process does not mean its instructions are already executing on the CPU.

### 5. The OS Prepares Memory and Resources

The process environment may include:

| Memory area | Purpose |
| :-- | :-- |
| Code segment | Executable instructions |
| Data segment | Static and global data |
| Heap | Dynamic memory allocation |
| Stack | Function calls and local variables |
| Shared libraries | Dynamically linked code |
| Page tables | Virtual-to-physical address mapping |

> [!WARNING]
> The whole program is not loaded into RAM immediately. Modern systems use **demand paging** and load parts as needed.

![Memory and resource preparation](./image%20copy%203.png)

### 6. The OS Sets Initial Resources

The OS sets up:

- Command-line arguments
- Environment variables
- Standard input
- Standard output
- Standard error
- File descriptors or handles
- Permissions
- User identity

### 7. The Scheduler Makes the Process Runnable

The process enters the **ready queue**.

```text
Process created
      |
      v
Memory and resources prepared
      |
      v
Ready queue
      |
      v
Scheduler chooses process
      |
      v
CPU executes from entry point
```

The process's entry point is the location where execution begins. It is similar to `main()` in C++ or Java.

### 8. The App Uses OS Services

After execution starts, the app requests OS services:

- Files
- Memory
- Network
- Window display
- GPU
- Audio
- Devices

![Complete launch process](./image%20copy%205.png)

---

## Internal Process Structure

The OS creates a managed execution environment containing the information needed to run and control the process.

![Internal process structure](./image%20copy%204.png)

| Component | Purpose |
| :-- | :-- |
| Process ID | Identifies the running instance |
| Process state | Running, ready, waiting, or blocked |
| Virtual address space | Gives the process an isolated memory view |
| Page tables | Map virtual addresses to physical memory |
| Stack | Stores function calls and local variables |
| Heap | Supports dynamic memory allocation |
| Code/data mappings | Hold executable code and static data |
| Shared libraries | Provide dynamically linked OS or app libraries |
| File descriptor table | Tracks open files, sockets, and pipes |
| Permissions/user identity | Controls access rights |
| Scheduler information | Stores priority, policy, and runtime data |

---

## Opened Does Not Mean Running

An opened app may be a process but not currently execute on the CPU.

| State | Meaning |
| :-- | :-- |
| Running | Executing on the CPU |
| Ready | Waiting for CPU time |
| Blocked on disk | Waiting for disk I/O |
| Waiting for network | Waiting for network data |
| Waiting for input | Waiting for user input |
| Sleeping | Waiting for a timer |
| Waiting for an event | Waiting for a resource or required event |

**Example:** If the CPU is busy, a newly opened app can be ready but not running yet.

---

## Interview Questions

<details open>
<summary><strong>What is the difference between a program and a process?</strong></summary>

A program is passive executable code stored on disk. A process is an active running instance with memory, state, permissions, and open resources.
</details>

<details>
<summary><strong>What happens when I run a terminal command?</strong></summary>

The shell requests the OS to start the program. The OS locates it, creates a process, prepares resources, and schedules it for CPU execution.
</details>

<details>
<summary><strong>Does one app always mean one process?</strong></summary>

No. A browser can have multiple processes for tabs, extensions, and its main application.
</details>

<details>
<summary><strong>Is the full program loaded into RAM immediately?</strong></summary>

No. The OS loads needed parts and may load more code and data on demand through demand paging.
</details>

<details>
<summary><strong>What does app launch connect?</strong></summary>

It connects executable loading, process creation, memory setup, resource setup, scheduling, and system calls.
</details>

---

## Key Takeaways

- [x] A program is passive; a process is active.
- [x] Opening an app triggers several OS-managed steps.
- [x] The OS finds the executable and creates a process.
- [x] Memory, libraries, permissions, and file descriptors are prepared.
- [x] The scheduler decides when the process receives CPU time.
- [x] The full program is not always loaded into RAM immediately.
- [x] Opening an app does not always mean it is executing right now.
