# Process Creation and Termination: How a Process Enters and Leaves

> 🎯 **Big idea:** A process enters the system, runs safely, and leaves **without unmanaged state behind**. In Unix-like systems, **`fork`** creates it, **`exec`** gives it a new program, **exit** ends it, and the parent's **`wait`** clears the last record.

---

## 🤔 Why Creation and Termination Matter

You meet these rules in terminal commands, browser renderer processes, backend workers, build tools, test runners, containers, and service supervisors.

The OS must handle **entry, execution, waiting, exit, and cleanup** in an organized way. A simple lifecycle makes a stronger system.

### What the OS Sets Up

A process is not just started randomly. The OS first prepares what it needs to manage it:

| Setup task | In simple words |
| :-- | :-- |
| 👑 **Allocate kernel structures** | Make the kernel's record of the process (the PCB) |
| 🪪 **Assign a PID** | Give it a unique number |
| 👶 **Set the parent-child relationship** | Note who created it |
| 🧠 **Prepare address-space behavior** | Decide what memory it sees |
| 📅 **Set the scheduling state** | Prepare it for the scheduler |
| 📄 **Set file descriptor behavior** | Decide which open files it gets |
| 👤 **Set credentials and limits** | Whose rights it has, and how much it may use |
| 🙋 **Make it runnable** | Put it in line for the CPU |

### The Process Tree

On a typical Linux system, the first process started at boot is **`init` or `systemd`**. It is the first user-space process and has **PID 1**. Other processes form a **tree** below it.

![Process tree under systemd, and the setup for each new process](./01-process-tree.svg)

The tree is simplified: real systems have more processes in between.

💡 **Tip:** On macOS, PID 1 is `launchd`. Check yours with `ps -p 1 -o pid,comm`.

---

## 🪜 Process Lifecycle

![The seven steps in the life of a process](./02-lifecycle.svg)

| Step | What happens |
| :-- | :-- |
| 1. **Created** | A system call like `fork()` creates it. The OS allocates a **PCB** and other resources. |
| 2. **Made runnable** | It enters the **ready queue** and waits for CPU time |
| 3. **Executed** | The scheduler puts it on the CPU. It starts or resumes. |
| 4. **Maybe `exec()`** | It may replace its program with a different one |
| 5. **Exits or is killed** | It calls `exit()`, or a signal or another process ends it |
| 6. **Parent waits** | The parent collects the exit status with `wait()` or `waitpid()` |
| 7. **OS cleans up** | The OS removes the last record (the PCB) |

⚠️ **When is memory freed?** Most resources, such as memory and open files, are released at **exit** (step 5). Only a **small record** stays until the parent collects the status: PID, exit status, and accounting data.

The **parent-child relationship** is central here. The parent creates a child, the child may run a new program, the child exits, and the parent collects the result. This last step stops dead child processes from piling up.

---

## 👶 fork: Creating a Child Process

In Unix-like systems, `fork()` creates a child by **duplicating the calling process**.

- **Before `fork()`:** one process, the parent.
- **After `fork()`:** two separate processes. **Both continue** from the line after `fork()`, each with its own execution state.

![fork returns once in the parent and once in the child](./03-fork-returns-twice.svg)

| Who | What `fork()` returns |
| :-- | :-- |
| ⚙️ **Parent** | The **child's PID** |
| 👶 **Child** | **0** |
| ❌ **Failure** | **-1** in the parent. No child is created. |

> 📌 **Remember:** You call it once, but <mark>**`fork()` returns twice**</mark>: once in the parent and once in the child. The return value tells each one who it is.

### Who Runs First?

**Not guaranteed.** The scheduler may run the parent first or the child first. Do not assume an order in code unless you use **synchronization** (for example, the parent calls `wait()`).

---

## 🧠 Memory After fork

Parent and child have **separate address spaces**. They may start with the same values, but a normal memory change in the child does **not** change the parent.

**Example:** `x = 10` before `fork()`. The child sets `x = 99`. The parent still sees `10`.

### Copy-on-Write (CoW)

Copying all memory at once would be slow. So modern Linux may let both processes **share the same physical pages** at first. This is safe because nobody has changed them yet.

![Copy-on-write before and after a write](./04-copy-on-write.svg)

> 📌 **Remember:** <mark>**A page is copied only on write**</mark>. `fork()` stays cheap, and each process still sees its own memory.

🌍 **Example:** Two people read one printed plan. Only when one wants to write on a page does that person get a copy of **that page**.

---

## 💿 exec: Replacing the Current Program

`exec` does **not** create a new process. It replaces the current **process image** (the program loaded in the process) with a new program.

![exec keeps the PID and replaces the program](./05-exec-same-pid.svg)

| | Stays or changes? |
| :-- | :-- |
| 🪪 **Process identity, including PID** | Usually stays the same |
| 📄 **Open file descriptors** | Normally stay open, unless marked **close-on-exec** |
| 📜 **Code, data, heap, stack** | Replaced |
| **Arguments (`argv`) and environment** | The new ones are used |

**A successful `exec` never returns** to the old code, because that code is gone. If `exec` does return, it **failed** (`-1`).

> 📌 **Remember:** `fork` creates a process. `exec` changes the program inside it: <mark>**same PID, new program**</mark>.

💡 **Tip:** `exec` is a family of calls: `execve`, `execvp`, `execl`, and others. They differ in how you pass the program, arguments, and environment.

---

## 🐚 Why fork and exec Are Separate

The gap between them gives the shell **flexibility**. It creates a child, prepares that child carefully, and then runs the target program inside it.

1. **Fork child:** create a new process with `fork()`.
2. **Prepare child setup:** set the resources or permissions the child needs.
3. **Redirect input/output:** set up standard input, output, or error.
4. **Set environment:** set environment variables for the new program.
5. **Connect pipes:** let it talk to other processes, as in `ls | wc -l`.
6. **Exec target program:** replace the child's program using `exec()`.

### Example: `ls > out.txt`

1. The shell **forks a child**. The child inherits the environment and open file handles.
2. The **child** points its standard output to `out.txt`.
3. The child **execs** `ls`. `ls` writes to standard output as usual, and the text lands in the file.

![Redirection steps for ls > out.txt](./06-ls-redirect.svg)

This works because open file descriptors normally **survive `exec`**. `ls` does not even know about the redirection.

> 📌 **Remember:** `fork` makes the process, `exec` swaps the program, and <mark>**setup happens between fork and exec**</mark>. Together they let the shell run programs flexibly.

---

## 🛑 Termination, wait, and waitpid

A child eventually finishes or is killed. The parent needs a way to learn what happened.

### Ways a Process Ends

| Way | Example |
| :-- | :-- |
| ✅ **Normal exit** | Return from `main`, or call `exit` |
| ❌ **Error exit** | A **non-zero** exit status |
| 🔔 **Killed by a signal** | `SIGTERM`, `SIGKILL`, or a segmentation fault (`SIGSEGV`) |
| 🗄️ **Supervisor termination** | Timeout, restart policy, service shutdown |

### What the OS Usually Does

1. **Stops** the process from running.
2. **Releases** most of its memory.
3. **Closes** its resources, or lowers their reference count if others still use them.
4. **Records** the exit status.
5. **Notifies** the parent (with `SIGCHLD`).
6. **Keeps a minimal record** until it is reaped. This is the **zombie entry**.

![From exit to zombie to reaping](./07-termination-and-reaping.svg)

### What wait and waitpid Do

They let the parent:

- **wait** for a child to change state (by default, to end),
- learn **which child** finished,
- collect its **exit status**,
- let the OS **remove the zombie record**. This is called **reaping**.

`wait()` takes **any** child. `waitpid()` can wait for **one specific** child.

> 📌 **Remember:** Exit is both **cleanup** and **status reporting**. Exit frees the memory, and <mark>**`wait()` clears the last record**</mark>.

---

## 📜 Try It: fork, exec, and wait in C

This tiny program does what a shell does. It runs the command you give it, waits, and prints how it ended.

```c
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    if (argc < 2) return 1;

    pid_t pid = fork();
    if (pid == -1) {                       // fork failed: no child exists
        perror("fork");
        return 1;
    }

    if (pid == 0) {                        // child: fork() returned 0
        printf("child:  my PID is %d\n", getpid());
        fflush(stdout);                    // print now; exec throws the buffer away
        execvp(argv[1], &argv[1]);         // become the new program
        perror("exec");                    // we get here only if exec failed
        _exit(127);
    }

    int status;                            // parent: fork() returned the child's PID
    waitpid(pid, &status, 0);              // wait for that child and reap it
    if (WIFEXITED(status))
        printf("parent: child %d exited with status %d\n", pid, WEXITSTATUS(status));
    else if (WIFSIGNALED(status))
        printf("parent: child %d was killed by signal %d\n", pid, WTERMSIG(status));
    return 0;
}
```

Save it as `run.c`. This is real output from macOS (your PIDs will differ):

```text
$ cc -Wall -o run run.c

$ ./run sh -c 'echo "sh:     my PID is $$"; exit 3'
child:  my PID is 66037
sh:     my PID is 66037
parent: child 66037 exited with status 3

$ ./run nosuchprogram
child:  my PID is 66039
exec: No such file or directory
parent: child 66039 exited with status 127

$ ./run sh -c 'kill -TERM $$'
child:  my PID is 66041
parent: child 66041 was killed by signal 15
```

- **Run 1:** the PID is the same before and after `exec`. The parent receives status `3`.
- **Run 2:** `exec` failed, so it returned and the old code continued. Shells also use `127` for "command not found".
- **Run 3:** a signal ended the child, so there is a **signal number** instead of an exit status. `15` is `SIGTERM`.

---

## ⚖️ Zombies and Orphans

People often mix these up, but they are opposites.

| | 🧟 Zombie | 🧍 Orphan |
| :-- | :-- | :-- |
| **Child** | **Dead** (terminated) | **Alive** (still running) |
| **Parent** | Has **not collected** the status | Has **terminated** |
| **Uses CPU?** | No | Yes, when it runs |
| **What is left** | PID, exit status, minimal accounting | A full, normal process |
| **Who fixes it** | The parent, with `wait()` or `waitpid()` | An `init`-like process or subreaper adopts it |

> 📌 **Remember:** <mark>**Zombie: dead child. Orphan: dead parent.**</mark>

### Why Zombie Cleanup Matters

One zombie is tiny. But a **long-running parent** that never calls `wait()` leaves more and more of them, and they slowly fill the **process table**.

This matters most for programs that create many children: **servers, shells, job runners, container entrypoints, and process supervisors**.

### What Happens to an Orphan

- **Linux, macOS, and other Unix-like systems:** an `init`-like process (PID 1) adopts it. On Linux, a **subreaper** can adopt it instead: an ancestor process that asked for this job. The new parent handles cleanup later.
- **Windows:** behavior differs. By default, a child is **not** terminated just because its parent exits or crashes, so background children may keep running. It **can** be terminated with the parent, for example when both are in a **job object** set to kill its processes on close.

---

## 🔔 Signals

Signals are a way to **control process behavior**. The `kill` command sends a signal to a process. Despite its name, it can send any signal, not only ones that kill.

```bash
kill -SIGTERM 1234
```

`SIGTERM` is the **signal type** and `1234` is the **PID**.

![Common signals and which ones a program can catch](./08-signals.svg)

| Signal | Meaning | Can the program catch it? |
| :-- | :-- | :-- |
| 🔔 `SIGTERM` | Polite request to terminate | Yes, so it can **clean up** first |
| 🛑 `SIGKILL` | Forceful kill | **No.** Cannot be caught, blocked, or ignored. |
| ⏸️ `SIGSTOP` | Pause | **No.** Cannot be caught, blocked, or ignored. |
| 🏃 `SIGCONT` | Resume | Yes, but the process resumes either way |
| 👶 `SIGCHLD` | A child changed state (sent to the parent) | Yes, often used to call `wait()` |

> 📌 **Remember:** <mark>**`SIGTERM` asks. `SIGKILL` forces.**</mark> Plain `kill 1234` sends `SIGTERM`. Try it first, so the program can save its work.

---

## 🚧 Process Creation Can Fail

Creation is **not guaranteed**. The OS may refuse, and it then returns an **error to the calling process** (for `fork()`, that is `-1`).

| Reason | Example |
| :-- | :-- |
| ⚙️ **Too many processes** | The maximum number of processes is reached |
| 🧠 **Not enough memory** | No memory left for the new process |
| 🪪 **No free PIDs** | Every available process ID is in use |
| 🔒 **Permissions** | The caller is not allowed to do it |
| 📦 **Container or cgroup limits** | A container may only have 100 processes |
| 🚧 **Resource limits** | Set with tools like `ulimit` |

💡 **Tip:** `ulimit -u` shows how many processes your user may have.

---

## 🤝 Light Linux Note: clone

`clone` is a **lower-level** way to create tasks with **controlled sharing**. It can create a process or a thread, depending on what is shared:

- ⚙️ **Process:** shares **less**.
- 🧵 **Thread:** shares **more**, such as memory and open files.

The high-level idea is enough: `clone` gives **fine-grained control** over what is shared.

---

## 🐚 Terminal Command Flow

The **terminal** is only the interface. The **shell** is the process that reads and runs your commands. For a command such as `ls -l`, the shell creates a child, and that **child becomes the command**.

![Who does what when you run ls -l](./09-shell-command-flow.svg)

1. You type a command in the shell.
2. The shell calls **`fork()`**.
3. The parent shell and the child **both exist**.
4. The **child** prepares redirection, pipes, or environment if needed.
5. The **child** calls **`exec(command)`**.
6. The command **runs**.
7. The **parent waits** for a foreground command.
8. The command **exits**.
9. The parent **collects the status**, and the prompt returns.

The parent can start waiting (step 7) while the child is still at steps 4 to 6. In short:

```text
Shell -> fork -> child -> exec(command) -> command runs -> exit -> parent wait returns -> shell prompt returns
```

> 📌 **Remember:** <mark>**The shell's child becomes the command**</mark>. The shell itself usually does not.

💡 **Why "usually"?** **Builtins** such as `cd` run inside the shell itself. A child could only change **its own** folder, not the shell's. With `&` (as in `sleep 10 &`), the shell does not wait before showing the prompt.

---

## 🌍 Real-Life Example: Renovating a House

Priya's company renovates houses. Each **job** is a process. It has a **job number**, a **folder** of plans, and a **peg** on the office board. Priya's main job is number 57.

![House renovation as fork, exec, exit, wait, orphan, and signals](./10-house-renovation.svg)

1. **She needs a painting job.** The office copies her folder for a new job, number 58. Her folder now has a note: "new job is **58**". The copy's note says "**0**, you are the new one". This is **`fork`**.
2. **Job 58 gets ready.** Its results will go in the blue tray, not on Priya's desk. This is **redirection**, done before `exec`.
3. **Its plans are swapped.** The copied plans go out, and the painting plan comes in. The number is still 58, and the blue tray is still in use. This is **`exec`**.
4. **Painting ends.** The tools go back, and a slip is left: "0 = fine" or "1 = ran out of paint". This is **exit** with an **exit status**.
5. **The slip hangs on peg 58.** Nobody is working, but the peg is taken. This is a **zombie**.
6. **Priya reads and signs the slip.** The peg is free again. This is **`wait`**, or reaping.

**What if Priya's job closes first?** Painting carries on, so job 58 is an **orphan**. The duty manager takes it over and will sign its slip later, like **`init`**.

| In the computer | In the renovation |
| :-- | :-- |
| 🖥️ **OS** | The office that runs the board |
| ⚙️ **Parent process** | Priya's main job, number 57 |
| 👶 **Child process** | The painting job, number 58 |
| 🪪 **PID** | The job number |
| 🧠 **Copy-on-write** | Both jobs read one set of plans. A page is copied only when someone wants to write on it. |
| 💿 **`exec`** | New plans in the folder, same job number |
| 🛑 **Exit** | Work ends and the tools go back |
| ✏️ **Exit status** | The slip: 0 = fine, anything else = a problem |
| ⏳ **`wait()`** | Priya waits for the slip, then signs it |
| 🧟 **Zombie** | Finished job, unsigned slip, peg still taken |
| 🧍 **Orphan** | Painting goes on after Priya's job is closed |
| **`init` (PID 1)** | The duty manager who takes over |
| 🚧 **`fork()` fails** | No free pegs, so no new job is opened |

**The signals in this story:**

| Signal | In the renovation |
| :-- | :-- |
| 🔔 `SIGTERM` | "Please wrap up." The painters can close the paint cans first. |
| 🛑 `SIGKILL` | The office changes the locks and shuts the job. No time to tidy up. |
| ⏸️ `SIGSTOP` | "Everyone stop." |
| 🏃 `SIGCONT` | "Carry on." |
| 👶 `SIGCHLD` | A message to Priya: "Job 58 has news." |

**Now see why the details matter:**

- **Zombie:** Changing the locks on a finished job does nothing. Only a signature frees the peg. In the same way, `SIGKILL` cannot remove a zombie.
- **Long-running parents:** If Priya opens jobs all year and never signs slips, the board fills up. Then no new job can start.

⚠️ **Where the story stops:** Real painters start fresh. After `fork()`, the child is a **running copy** of the parent and continues from the **same line of code**. Also, painters could ignore a "stop" message, but a process **cannot** ignore `SIGSTOP`.

---

## 📝 Summary

- Creation and termination are about **controlled entry and safe exit**. The OS creates the needed structures, tracks parent and child, and cleans up after the end.
- **Lifecycle:** creation, runnable, execution, possible `exec`, exit, parent wait, cleanup.
- **`fork()`** creates a child by duplicating the calling process. It returns twice: once in the parent, once in the child.
- Parent and child have **separate address spaces**, even if the values start the same.
- **Copy-on-write** lets modern Linux share physical pages until a write happens.
- **`exec`** replaces the current program without creating a new process.
- **`wait` / `waitpid`** let the parent collect the child's status and avoid zombies.
- **Zombie cleanup** matters for long-running parents: servers, shells, job runners, container entrypoints, supervisors.
- **Orphans** are adopted by an `init`-like process or subreaper in Unix-like systems.
- **Signals** control behavior.
- **Creation can fail** because of limits, memory pressure, permissions, or container controls.

> 🎯 **Core idea:** `fork` creates, `exec` replaces, exit reports, and `wait` cleans up.
