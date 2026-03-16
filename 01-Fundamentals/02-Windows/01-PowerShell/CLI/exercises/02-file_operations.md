# Exercise 2 — File Operations

---

## Context

You can now move around the filesystem. This exercise focuses on manipulating files: creating, writing, reading, copying, renaming, deleting, and searching content inside files. Everything follows the Verb-Noun pattern — there is a consistent cmdlet for every action.

Work inside the `ps-lab` folder you created in the [navigation module](01-navigation.md). Make sure you are in that folder before starting.

---

## Tasks

### Create and manipulate files

1. Inside `ps-lab`, create a subdirectory called `lab-files`.

2. Inside `lab-files`, create an empty text file called `report.txt`.

3. Write the text `"Line one"` into `report.txt`. Then add a second line `"Line two"` to the same file without erasing the first line.

   > **Hint:** there are two different cmdlets for writing content to a file — one replaces, the other appends. The nouns are the same; the verbs are different.

4. Read the contents of `report.txt` and print them to the screen.

5. Make a copy of `report.txt` named `report-backup.txt` in the same directory.

6. Rename `report-backup.txt` to `archive.txt`.

7. Delete `archive.txt`.

---

### Working with content

8. Create a file called `words.txt` inside `lab-files`, containing these five words, one per line: `alpha`, `beta`, `gamma`, `delta`, `epsilon`. Do this in a single command using an array — not by writing five separate lines.

   > **Hint:** in PowerShell, an array is written as `@("item1", "item2", "item3")`. You can pipe an array into the cmdlet that writes content.

9. Read only the first 3 lines of `words.txt`. Use the pipeline with `Select-Object` to limit the output.

10. Count how many lines `words.txt` has, without printing all the content. There are multiple ways — find one.

11. Search for the word `"beta"` inside `words.txt`. Find the cmdlet that searches file content by pattern — it should show you the filename, line number, and matching line in its output.

12. Now search across all `.txt` files in the entire `ps-lab` folder (including subdirectories) for the word `"Line"`.

---

### Permissions

Windows controls file access through **Access Control Lists (ACLs)** (Oh no ... *PTSD kicks in*). Each file has a list of entries defining which users or groups can read, write, execute, or modify it.

13. Inspect the permissions on your `ps-lab` folder. Who has access? What level of access (Read, Modify, Full Control) do they have?

    > **Hint:** there is a cmdlet whose noun is `Acl`.

14. Inspect the permissions on `C:\Windows\System32\cmd.exe` and compare them to your `ps-lab` folder. Why are the permissions different?

---

## Record your findings

Add to `ps-lab\notes.txt`:

- What is the difference between the two cmdlets you used in task 3 (the one that replaces vs. the one that appends)?
- What cmdlet searches file content by pattern? How is it different from `Where-Object`?
- Who has Full Control on `cmd.exe`? Who has only Read access?
