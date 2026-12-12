# OS and Protection

> **Big idea:** The OS is not only a resource manager. It is also a **safety boundary**: one app's bug or attack should not easily harm other apps, users, or the OS itself.

---

## Why OS Protection Is Needed

A system holds **private files, devices, memory, CPU**, and other resources that apps should not freely control.

Without protection:

- One app can **overwrite** another app's memory.
- One app can **read private files**.
- One app can **damage devices**.
- One app can **consume all CPU or memory**.
- One crash can **bring down the whole system**.

![Without protection, one bad app can harm everything](./01-why-protection.svg)

Protection must guard three things: **apps, users, and the operating system**.

> **Remember:** The goal is simple. One app's bug or attack should not easily harm other apps, users, or the OS.

The OS builds this safety in **five layers**:

| Layer | Protects against |
| :-- | :-- |
| 1. User mode vs. kernel mode | Apps taking privileged control |
| 2. Virtual memory | Apps touching each other's memory |
| 3. File permissions | Apps reading or changing data they do not own |
| 4. Controlled device access | Apps controlling hardware directly |
| 5. Resource limits and isolation | One app using up everything |

---

## Layer 1: User Mode and Kernel Mode

The first layer splits the system into two privilege levels.

| User mode | Kernel mode |
| :-- | :-- |
| Normal apps run here | OS kernel runs here |
| **Limited** privileges | **Privileged** access |
| Cannot directly control hardware or page tables | Manages hardware and resources |

A user app can do its normal work, but it cannot directly touch critical hardware or the internal memory-management structures.

### System Calls: The Controlled Gate

When an app needs a privileged service, it **cannot do it itself**. It must ask the kernel through a **system call**.

1. The user app makes a **system call**.
2. The kernel **checks** the request.
3. If allowed, the work happens **in kernel mode**.
4. The **result returns** to the user app.

![User mode, kernel mode, and the system call gate](./02-user-kernel-mode.svg)

**Analogy:** A bank customer cannot walk into the vault. They ask the teller (system call), the teller checks the request, and the teller fetches the money.

> **Remember:** System calls are the controlled gate into the kernel. Apps cannot freely modify hardware or take privileged access on their own.

---

## Layer 2: Process Isolation Using Virtual Memory

Each process gets its **own virtual address space**: a private view of memory.

The same virtual address can point to **different physical memory** in different processes:

| Process | Virtual address | Maps to physical memory |
| :-- | :-- | :-- |
| Process A | `0x1000` | X |
| Process B | `0x1000` | Y |

Both see the same address value, but they are **not** using the same memory.

![Each process gets its own private virtual memory](./03-virtual-memory-isolation.svg)

If a process touches **forbidden memory**:

```text
Bad memory access -> CPU raises a fault -> OS handles it -> process gets a segmentation fault
```

> **Remember:** Virtual memory gives each process a **private world** to work in.

---

## Layer 3: File Permissions and User Identity

When a process tries to open a file, the OS checks:

- **Which user** is running it
- **Which group** the user belongs to
- **Who owns** the file
- **Read, write, and execute** permissions
- The **requested operation**

**Example:** A process opens `notes.txt`. The OS verifies identity, ownership, permissions, and the operation.

- Allowed -> the file **opens**.
- Denied -> the OS returns an error such as **Permission denied**.

![Every file open goes through an OS permission check](./04-file-permissions.svg)

A file can **exist** and access can **still fail**:

```bash
$ cat secret.txt
cat: secret.txt: Permission denied
```

**Tip:** `ls -l secret.txt` shows the owner, group, and `rwx` bits the OS checks.

> **Remember:** "Permission denied" means OS protection is **working**.

---

## Layer 4: Controlled Device Access

Device access is powerful, so the OS **mediates** it. Apps may want a **camera, microphone, disk, network card, printer, or GPU**, but **direct control is blocked**. They must ask through **system calls**.

How the OS keeps device access safe:

| Mechanism | Job |
| :-- | :-- |
| **Device drivers** | Help the OS understand and talk to the hardware |
| **Permission checks** | Verify the app is allowed to use the device |
| **System calls** | Controlled interface for requesting services |
| **Controlled I/O paths** | Route I/O through safe paths |

The flow, from start to finish:

1. The app **requests** device access.
2. The OS **validates** the request, **checks permissions**, and **routes** it.
3. The OS uses **drivers** and **controlled I/O paths**.
4. The device **performs** the operation.
5. The **result returns** to the app.

![Apps reach devices only through the OS](./05-device-access.svg)

**Example:** A video-call app asks for the camera. The OS checks permission (the "Allow camera?" popup), then the camera driver does the actual work.

---

## Layer 5: Resource Limits and Isolation

Protection also means stopping **resource abuse**. A buggy or malicious app should not take all the resources and hurt the **stability and performance** of other apps.

So the OS enforces **per-process limits** on:

- CPU
- Memory
- Number of processes
- Open files
- Disk usage
- Container resources

![Resource limits: no process can take everything](./06-resource-limits.svg)

### Linux Examples

| Mechanism | What it does |
| :-- | :-- |
| **cgroups** | **Limit and monitor** resource usage (how much it can use) |
| **namespaces** | **Isolate views** of processes, mounts, network, users, and hostnames (what it can see) |

### Container Idea

A container process runs on the **same kernel** but sees a **restricted world**. Many containers share the host kernel; each gets a limited view of CPU, memory, disk, network, and devices.

![Containers: same kernel, restricted view](./07-containers.svg)

> **Remember:** Resource limits and isolation give **fairness, stability, and safety**.

---

## Real-System Examples of OS Protection

![Protection you can see in real systems](./08-real-examples.svg)

| Example | What happens | Protection layer |
| :-- | :-- | :-- |
| **Browser tab crash** | One tab process crashes; other tabs and the OS keep running | Process isolation |
| **Backend reads `/etc/shadow`** | File exists, but the OS blocks access | File permissions |
| **Container process list** | Container sees only its own processes; same system, different view | Namespaces |
| **Segmentation fault** | Process touches invalid or forbidden memory; the OS stops it so it cannot harm others | Virtual memory |

```bash
$ cat /etc/shadow
cat: /etc/shadow: Permission denied
```

> **Remember:** Protection is visible in **crashes, permission errors, containers, and process isolation**.

---

## Common Protection Confusions

| Confusion | Correct idea |
| :-- | :-- |
| Processes cannot communicate | They cannot **directly access** each other's memory, but they **can communicate using IPC** |
| Threads are isolated like processes | Threads in the same process **share memory**; one thread can corrupt shared data without proper **synchronization** |
| Containers are VMs | Containers usually **share the host kernel** and use **OS-level isolation** |
| Root means no protection | Root has **high privilege**, but systems can still use **sandboxing, capabilities**, and other layers |

---

## Interview Questions

**Q1. How does the OS stop one process from accessing another process's memory?**
Using **virtual address spaces, page tables, and CPU protection checks**. Each process gets an isolated virtual address space, so it cannot directly access another process's memory.

**Q2. Why do we need system calls?**
Apps run with **limited privilege**. System calls are the **controlled way** to request kernel services, so apps cannot directly do kernel-level work.

**Q3. Are threads isolated from each other?**
Not like processes. Threads in the same process **share memory**, so one thread can corrupt shared data. Threads need **synchronization**.

**Q4. How does the OS protect one app from another?**
With several layers working together:

- Apps run in **user mode**; the kernel runs in **privileged mode**.
- Apps request services through **system calls**.
- Each process gets **isolated virtual memory**.
- File and device access uses **permissions**.
- **Resource limits** stop one process from consuming everything.
- Containers add **namespaces and cgroups** for stronger isolation views.

---

## Summary

- OS protection exists because apps should not freely access **memory, files, devices, CPU**, or other sensitive resources.
- The OS protects **apps, users, and itself** by creating safety boundaries.
- **User mode** limits normal apps; **kernel mode** does privileged work.
- **System calls** are the controlled gate into the kernel.
- **Virtual memory** gives each process a private address space.
- **File permissions** protect data and users.
- **Device access** goes through drivers, permissions, system calls, and controlled I/O paths.
- **Resource limits and isolation** stop one process from consuming everything.

> **Core idea:** OS protection prevents one app's bug or attack from easily harming other apps, users, or the operating system.
