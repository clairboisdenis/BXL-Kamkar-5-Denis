# Mini-Project — System Audit Script


---

## Context

You are a junior analyst who has just been given access to a Windows machine. Your task is to write a PowerShell script that audits the machine and saves a clean, readable report.

You already did this manually yesterday — you collected information about users, processes, services, network connections, and event logs and wrote the answers in `notes.txt`. Today you automate it.

The functions you wrote in Exercise 2 are the building blocks. You will combine them, add the remaining sections, and produce a single script that collects everything and writes a structured report file.

---

## Rules

Save your script as `system_audit.ps1` in your `ps-lab` folder.

- **One function per section** — all data collection happens inside functions. The main body of the script only calls functions and writes output.
- **Start with a comment block** at the top of the script: what the script does, who wrote it, the date.
- **No hardcoded paths** — use environment variables for all paths (e.g. `$env:USERPROFILE`, `$env:COMPUTERNAME`).
- **Every function must have error handling** — if a section fails, it logs the error and the script continues to the next section. The script must never crash mid-run.
- **Use descriptive variable names** — no `$x`, `$tmp`, or `$d`.

---

## What the script must collect

### Section 1 — System identity
Computer name, OS name and version, current user, and when the system last started.

### Section 2 — User accounts
All local user accounts with their name, enabled/disabled status, and the date the password was last set.
Flag any account that is enabled but has never had a password set.

### Section 3 — Running services
All services that are currently running, sorted by name.

### Section 4 — Network connections
All established TCP connections, showing local address, local port, remote address, and remote port.
Flag any connection where the remote port is in this list: `4444, 1337, 31337, 5555, 9001`.

### Section 5 — Recent Security events
The last 20 entries from the Windows Security event log.
For each entry: the time it was created, the Event ID, and the first 100 characters of the message.

### Section 6 — Persistence locations
The contents of these two registry keys:
- `HKCU:\Software\Microsoft\Windows\CurrentVersion\Run`
- `HKLM:\Software\Microsoft\Windows\CurrentVersion\Run`

---

## Output

### Console progress

As the script runs, print a status line before and after each section:

```
[*] Collecting system identity...
[OK] Done.
[*] Collecting user accounts...
[OK] Found 4 accounts. 1 warning(s).
[*] Collecting running services...
[OK] Found 23 running services.
...
```

### Report file

Save the full report to a file named:

```
audit_<ComputerName>_<YYYY-MM-DD>.txt
```

in your `ps-lab` folder. The name should be built dynamically — use `$env:COMPUTERNAME` and `Get-Date` to construct it.

The report must have a clear header and section separators so that someone reading it later can understand the results without needing to run the script themselves.

### Error logging

If a section fails, write `[ERROR] Could not collect <section name>: <error message>` into the report at that section's location, and move on to the next section.

---

## Deliverable

Push to your training GitHub repository:
- `system_audit.ps1` — your script
- `audit_<YourComputerName>_<date>.txt` — the report your script produced when you ran it

---

## Going further (bonus)

If you finish early:

- For Section 4, also show the name of the process that owns each connection. The `OwningProcess` property on a TCP connection object gives you a PID — look up how to use that PID to find the process name.
- Add severity tags to findings: `[LOW]` / `[MEDIUM]` / `[HIGH]`. For example, an enabled user with no password set is `[HIGH]`, a connection on a risky port is `[HIGH]`, an automatically-starting service that is stopped is `[MEDIUM]`.
- Add a `-OutputPath` parameter to your script so the save location can be specified when you run it.

---
