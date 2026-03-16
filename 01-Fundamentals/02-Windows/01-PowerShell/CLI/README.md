# PowerShell — Day 1: The CLI

---

## What you will be able to do at the end of this day

- Open PowerShell and run commands
- Navigate the Windows filesystem and find files
- Create, read, write, copy, and delete files
- Query security-relevant system information: users, processes, services, network connections, event logs
- Understand why PowerShell is critical for both defenders and attackers

---

## Theory

### 0. Before you start: opening PowerShell

PowerShell is a program installed on every modern Windows machine. To open it:

1. Press **Windows + X** and select **Windows PowerShell (Admin)** or **Terminal (Admin)**
2. Alternatively: press **Windows key**, type `powershell`, right-click it, and select **Run as Administrator**

> Always run PowerShell as Administrator during these exercises. Some commands (like reading Security event logs) require elevated privileges.

> By the way, what does mean `"elevated privileges"` in OS concept?

When PowerShell opens, you see a window with a **prompt** that looks something like:

```
PS C:\Users\Alice>
```

This tells you:
- `PS` — you are in PowerShell (not the old CMD)
- `C:\Users\Alice` — your current location in the filesystem
- `>` — PowerShell is waiting for your input

You type a command after the `>`, press **Enter**, and PowerShell shows you the result. That is the entire interaction model: type a command, read the output, repeat.

---

### 1. What is PowerShell and why does it matter in security?

PowerShell is the primary shell in modern Windows environments. Microsoft created it to replace the old CMD shell and give administrators a real automation tool.

But PowerShell is not just a sysadmin tool. It is also one of the most commonly used tools by attackers — not because they install it, but because **it is already there on every Windows machine**. This technique is called **Living off the Land (LotL)**: attackers use legitimate built-in tools so their activity blends in with normal system use. PowerShell is consistently in the top 3 of LotL tools seen in real-world attacks.

This means you need to understand it from both sides:
- As a **defender**: query your systems, audit configurations, detect anomalies
- As an **attacker**: enumerate environments, escalate privileges, persist

PowerShell is cross-platform (Windows, Linux, macOS), but many security-relevant commands — event logs, Windows services, the registry — are Windows-only. All exercises in this section require a Windows environment.

---

### 2. The key concept: PowerShell works with objects

You already know Python. In Python, when you call a function, you get back a value — a string, a number, a list of dictionaries. You can access properties, filter, sort.

PowerShell works the same way. Every command returns **objects**, not raw text. When you run `Get-Process`, you do not get a wall of characters — you get a collection of process objects. Each one has properties: `Name`, `Id`, `CPU`, `WorkingSet`, `StartTime`, and many more. You access those properties directly.

Think of it like getting a list of Python dictionaries. Each dictionary is one process. Each key is a property. You do not need to parse text — you just access the property you want.

---

### 3. The Verb-Noun pattern

Every PowerShell built-in command (called a **cmdlet**, pronounced "command-let") follows the pattern: `Verb-Noun`.

The **verb** tells you what action is performed. The **noun** tells you what it acts on.

| Verb | What it does | Example |
|---|---|---|
| `Get-` | Retrieves information (does not change anything) | `Get-Process` |
| `Set-` | Changes something that already exists | `Set-ExecutionPolicy` |
| `New-` | Creates something new | `New-Item` |
| `Remove-` | Deletes something | `Remove-Item` |
| `Start-` / `Stop-` | Starts or stops something | `Start-Service` |

This consistency is your best friend: when you do not know a command, you can guess it. Want to retrieve services? Try `Get-Service`. Want to create a file? Try `New-Item`. You will be right more often than not.

**Two commands you must know first:**

**`Get-Command`** — searches for commands. You do not need to memorize every cmdlet name. You need to know how to find them. Try these:

```powershell
Get-Command -Noun *process*     # Find all commands related to processes
Get-Command -Verb Get           # Find all Get- commands
Get-Command *service*           # Find anything with "service" in the name
```

**`Get-Help`** — shows the documentation for any command. This is your built-in manual.

```powershell
Get-Help Get-Process            # Full documentation
Get-Help Get-Process -Examples  # Just usage examples (most useful)
```

> **The rule for this module:** before asking your coach a question about how a command works, run `Get-Help <command> -Examples` first. The answer is almost always there.

---

### 4. The Pipeline

PowerShell uses the pipe character `|` to chain commands together. The output of one command becomes the input of the next.

Think of it like an assembly line: each station receives something, does one operation on it, and passes it along.

```powershell
Get-Process | Sort-Object CPU -Descending | Select-Object -First 5
```

Reading left to right:
1. `Get-Process` — get all running processes
2. `| Sort-Object CPU -Descending` — sort them by CPU usage, highest first
3. `| Select-Object -First 5` — keep only the top 5

Three cmdlets you will use in almost every pipeline:

**`Where-Object`** — filters a collection. Only objects where the condition is `$true` pass through. Inside the `{ }`, the variable `$_` represents the current object being checked.

```powershell
Get-Service | Where-Object { $_.Status -eq "Running" }
```

This means: get all services → keep only the ones where Status equals "Running".

**`Select-Object`** — picks which properties to show (like choosing columns in a table), or limits the number of results.

```powershell
Get-Process | Select-Object Name, Id, CPU     # Only these 3 columns
Get-Process | Select-Object -First 5          # Only the first 5 results
```

**`Sort-Object`** — sorts by a property.

```powershell
Get-Process | Sort-Object CPU -Descending     # Highest CPU first
```

You can chain these in any combination. The pattern `Get-Something | Where-Object { condition } | Sort-Object property | Select-Object columns` covers the vast majority of your work.

---

### 5. Key security commands — what they do and what they tell you

These are the commands you will use in the exercises. Understanding what each one returns — and what the output means — is the point. The exercises ask you to use them; figuring out the exact syntax is your research.

**`Get-LocalUser`** — returns all local user accounts on the machine. Key properties: `Name`, `Enabled` (can the account log in?), `LastLogon` (when did it last log in?), `PasswordLastSet` (when was the password last changed?). A `PasswordLastSet` of empty/null means a password was never set — which is a security concern.

**`Get-LocalGroup` / `Get-LocalGroupMember`** — returns local groups and their members. The `Administrators` group is the most important: every member has full control of the machine. If you see unexpected accounts in this group, that is a red flag.

**`Get-Process`** — returns all running processes. Key properties: `Name`, `Id` (PID), `CPU` (accumulated CPU time in seconds), `WorkingSet` (memory usage in bytes — note: bytes, not megabytes). You use this to spot unusual or unexpected processes.

**`Get-Service`** — returns all Windows services (programs that run in the background). Key properties: `Name`, `Status` (Running, Stopped), `StartType` (Automatic, Manual, Disabled). A service set to Automatic but currently Stopped is worth investigating — it may have crashed or been tampered with.

**`Get-NetTCPConnection`** — returns all current TCP connections. Key properties: `LocalAddress`, `LocalPort`, `RemoteAddress`, `RemotePort`, `State` (Established, Listen, etc.), `OwningProcess` (the PID of the process that owns this connection). Established connections to unexpected addresses are a primary indicator of compromise.

**`Get-WinEvent`** — returns events from the Windows Event Log. Windows logs a vast amount of system activity. Key properties: `TimeCreated`, `Id` (event type number), `LevelDisplayName` (Information, Warning, Error), `Message`. The Security log requires Administrator rights. Important Event IDs:
- **4624** — successful logon
- **4625** — failed logon (repeated failures = possible brute-force)
- **4720** — user account created
- **4728 / 4732** — user added to a security group

---

### 6. Execution Policy

Execution policy controls whether PowerShell runs script files (`.ps1`). It is a safety net against running scripts accidentally — but it is **not** a real security boundary. An attacker who already has access to run `powershell.exe` can bypass it trivially. You will explore this in the exercises.

| Policy | What it does |
|---|---|
| `Restricted` | No scripts run at all (default on most Windows client machines) |
| `RemoteSigned` | Local scripts run; downloaded scripts must be signed |
| `Unrestricted` | All scripts run (with a warning for downloaded ones) |
| `Bypass` | Nothing blocked, no warnings |

You will set `RemoteSigned` today so you can run scripts in Day 2.

---

## Exercises

Work through these in order. Each exercise builds on the previous one — files and folders created in earlier exercises are used in later ones.

> **How to approach these exercises:** You are not expected to know the commands yet. Use `Get-Help`, `Get-Command`, and the Microsoft documentation to find what you need. The research is part of the skill you are building.

1. [Navigation & Filesystem](./exercises/01-navigation.md)
2. [File Operations](./exercises/02-file_operations.md)
3. [System & Security Enumeration](./exercises/03-security_enumeration.md)
4. [Execution Policy & Environment Variables](./exercises/04-execution_policy.md)
5. [Trial of Might — UnderTheWire](./exercises/05-wargame.md)

---

## Reference

- `Get-Help <command> -Examples` — always your first stop
- [SS64 PowerShell Quick Reference](https://ss64.com/ps/)
- [Microsoft PowerShell Documentation](https://docs.microsoft.com/en-us/powershell/)
