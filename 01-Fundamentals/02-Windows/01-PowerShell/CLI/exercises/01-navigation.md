# Exercise 1 — Navigation & Filesystem

> **How to approach these exercises:** You are not expected to already know the commands. Use `Get-Help`, `Get-Command`, and the Microsoft documentation to find what you need. Struggling to find the right command and reading documentation is not a sign that you are slow — it **is** the exercise.

---

## Context

Before doing anything else in PowerShell, you need to know how to see where you are, move around the filesystem, and find things. These are the most basic operations — every other exercise builds on them.

Make sure PowerShell is open as Administrator (see Theory section 0 in [README.md](../README.md) if you are not sure how).

---

## Tasks

### Your first commands

1. Print your current working directory — the folder PowerShell is operating in right now.

   > **Hint:** the verb is `Get`, and the noun describes a position or place. Try `Get-Command *location*` if you are stuck.

2. List the contents of your current directory — you should see files and folders.

3. Navigate to `C:\Windows\System32` and list what is inside it. There are a lot of items. Find a way to count how many items are in that directory without scrolling through the list manually.

   > **Hint:** look at `Measure-Object` with `Get-Help`

4. Navigate back to your home directory. Do not type the full path — use the environment variable that holds your home folder path: `$env:USERPROFILE`.

---

### Set up your working folder

You will use a folder called `ps-lab` for all exercises. Create it now.

5. Create a folder called `ps-lab` inside your home directory.

   > **Hint:** the verb to create something new is `New-`. The noun is `Item`. You will need to specify that the item type is a Directory.

6. Navigate into `ps-lab` and verify you are inside it by printing your current location.

7. Inside `ps-lab`, create an empty text file called `notes.txt`. This is your notes file — you will add answers to it throughout the day.

8. Write the text `"Exercise 1 complete"` into `notes.txt`.

   > **Hint:** look for cmdlets with `Content` in the noun.

---

### PSDrives

PowerShell does not only navigate the filesystem. It uses a concept called **PSDrives** — virtual drives that map to different data stores. The filesystem is one of them. The Windows registry, environment variables, and the certificate store are others — and they are all navigable with the same commands you just learned.

9. List all available PSDrives. Besides the filesystem drives like `C:`, what others do you see? In particular, what do `HKCU:`, `HKLM:`, and `Env:` represent?

10. Navigate into the `Env:` drive and list its contents. These are all the environment variables available on your machine.

11. Navigate into the registry and look at this key:
    `HKCU:\Software\Microsoft\Windows\CurrentVersion\Run`

    List its contents. What is stored there? What programs are registered to run automatically when you log in?

    > **Security note:** the `Run` registry key is one of the most common persistence locations used by malware. An attacker who wants their tool to survive a reboot will add it here. You will check this location again in the pentest module.

12. Navigate back to your `ps-lab` folder.

---

## Record your findings

Open `ps-lab\notes.txt` and add answers to these questions:

- What is the full path of your home directory?
- How many items are in `C:\Windows\System32`?
- What is the registry ?
- What programs are in the `Run` registry key?

> You will add to this notes file throughout your learning. Keep it open or come back to it after each exercise.

---

## Going further

These tasks use the pipeline (`|`) and filtering with `Where-Object`. If you have not read Theory section 4 in the [README](../README.md) yet, read it now before attempting these.

13. Find all files with a `.log` extension inside `C:\Windows`, searching all subdirectories recursively. You will encounter "access denied" errors on some folders — find a parameter that tells PowerShell to silently ignore errors and continue.

    > **Hint:** look at the `-Recurse`, `-Filter`, and `-ErrorAction` parameters of the command you use to list items.

14. Find all files larger than 10 MB inside `C:\Windows` (recursively). This requires filtering results based on a property of each file object — the `Length` property holds the file size in bytes. Use a pipeline with `Where-Object`.

    > **Hint:** 10 MB in bytes is `10 * 1024 * 1024`, which you can write as `10MB` — PowerShell understands size suffixes like `KB`, `MB`, and `GB`.

15. Add to `ps-lab\notes.txt`: how many `.log` files did you find in `C:\Windows`?
