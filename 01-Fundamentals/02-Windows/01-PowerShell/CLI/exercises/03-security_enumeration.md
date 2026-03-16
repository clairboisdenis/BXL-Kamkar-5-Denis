# Exercise 3 — System & Security Enumeration

---

## Context

Enumeration is the process of systematically collecting information about a system. It is one of the most fundamental habits in security — defenders enumerate their own systems to know what is running and catch anomalies; attackers enumerate compromised machines to understand what they have gained access to. The commands are the same. The intent is different.

Your goal here is not just to run commands — it is to **read the output and understand what it tells you** about the state of the machine.

Run all tasks as Administrator.

---

## Tasks

### System identity

1. Find the cmdlet that returns general information about the computer (OS name, version, architecture, computer name). The noun is `ComputerInfo`.

   Look at the output — it has a lot of properties. Use `Select-Object` with specific property names to show only: computer name, OS name, OS version, and architecture. Research which property names to use by running the cmdlet without any filter first.

2. Find out when the system was last started (last boot time). This property is available on the OS object returned by a cmdlet with the noun `OperatingSystem`.

---

### Users and groups

3. List all local user accounts. For each account note: name, whether it is enabled, and when it last logged on.

   > **Hint:** the noun is `LocalUser`.

4. Find out which accounts belong to the local `Administrators` group.

   > **Hint:** the noun is `LocalGroupMember`. You will need to provide the group name.

5. List all local groups on the machine. How many are there?

---

### Processes

6. List all running processes. Sort them so the one using the most CPU is at the top.

   > **Hint:** look at the `-SortBy` and `Sort-Object` options. The property name for CPU usage is `CPU`.

7. Look at the process list and try to identify any process whose name you do not recognise. Research what it does. Is it expected to be running on a server?

---

### Services

8. List all services that are currently **Running**.

   > **Hint:** use `Where-Object` to filter on the `Status` property.

9. Check the status of Windows Defender (its service name is `WinDefend`). Is it running?

   > **Hint:** `Get-Service` accepts a `-Name` parameter.

10. Find any services configured to start Automatically but currently Stopped. A service that should be running but is not could mean a crash — or tampering.

---

### Network connections

11. List all current TCP connections. Focus on the ones in the `Established` state — these are active connections happening right now.

    > **Hint:** the noun is `NetTCPConnection`. Use `Where-Object` to filter on the `State` property.

12. For one of the established connections, note the remote IP address and port. What does the port number tell you about what kind of connection it is? (Port 443 = HTTPS, port 53 = DNS, etc.)

---

### Event logs

13. Read the last 20 entries from the **Security** event log. What kind of information does each entry contain?

    > **Hint:** the cmdlet is `Get-WinEvent`. Use the `-LogName` parameter with the value `"Security"` and the `-MaxEvents` parameter.

14. Filter the Security log for Event ID `4625`. This event is recorded every time someone fails to log in. Are there any? When was the most recent one?

    > **Hint:** `Get-WinEvent` has a `-FilterHashtable` parameter. Research its syntax — you will pass it a hashtable with `LogName` and `Id` keys.

15. Filter the Security log for Event ID `4624` — successful logon. What information is in the message?

---

### Persistence locations

16. Check the contents of these two registry keys — they list programs that run automatically every time a user logs in:
    - `HKCU:\Software\Microsoft\Windows\CurrentVersion\Run`
    - `HKLM:\Software\Microsoft\Windows\CurrentVersion\Run`

    What is registered there? Is anything unexpected?

    > **Security note:** adding an entry to a `Run` key is one of the simplest and most common ways for malware to survive a reboot. You will audit these locations again in the Pentest module.

---

## Record your findings

Add to `ps-lab\notes.txt`:

- What OS version and architecture is running?
- How many local user accounts exist? How many are enabled?
- Which accounts are in the local Administrators group?
- Is Windows Defender running?
- Are any services configured to start automatically but currently stopped?
- How many failed logon events (4625) are in the Security log?
- What is registered in the two Run registry keys?

> These answers are a manual version of the system audit script you will automate on the next BIG module.

---

## Going further (bonus — if you finish early)

17. List all scheduled tasks that are currently enabled. Scheduled tasks are another common persistence location — an attacker can register a task that runs their tool every hour.

18. Revisit the process list. For one of the established TCP connections from task 11, find out which process owns it. The `OwningProcess` property on a TCP connection gives the PID. Try to look up that process by ID.

    > **Hint:** `Get-Process` accepts a `-Id` parameter.
