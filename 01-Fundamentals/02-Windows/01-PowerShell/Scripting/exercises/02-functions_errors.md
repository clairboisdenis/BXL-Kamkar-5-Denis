# Exercise 2 — Functions & Error Handling


---

## Context

These tasks build the components you will assemble in the audit project. Each function should do one thing, handle its own errors, and produce clean output. Pay attention to the structure as much as to the functionality.

Save all scripts in your `ps-lab` folder.

---

## Tasks

### Functions

1. Write a function called `Get-MachineInfo`. It should:
   - Take no parameters
   - Collect the following and return them as a single formatted string (or print them with `Write-Host`):
     - Computer name (use the environment variable)
     - Current logged-in user (use the environment variable)
     - OS name and version — find the cmdlet that returns `ComputerInfo`
     - When the system was last started — this property is on the object returned by `Get-CimInstance Win32_OperatingSystem`

   > **Hint:** `Get-CimInstance` is a cmdlet that queries system information. The class `Win32_OperatingSystem` gives you OS details and the `LastBootUpTime` property.

2. Write a function called `Test-ServiceStatus`. It should:
   - Take one parameter: a service name (as a string)
   - Return a hashtable with two keys: `Name` and `Status`
   - If the service exists and is running, `Status` should be `"Running"`
   - If the service exists but is stopped, `Status` should be `"Stopped"`
   - If the service does not exist at all, `Status` should be `"Not Found"`
   - The function must **never crash** regardless of what name is passed to it

   Test your function by calling it with `"WinDefend"`, `"Spooler"`, and `"fake_service_xyz"`. Print the result of each call.

   > **Hint:** you can use `-ErrorAction SilentlyContinue` to prevent a missing service from throwing an error, then check if the returned object is empty (`$null`).

3. Write a function called `Get-EnabledUsers`. It should:
   - Take no parameters
   - Return all local user accounts that are currently enabled
   - For each account, include at least: name, whether it is enabled, and the last time a password was set

   Print the result to the console.

4. Write a function called `Get-RunningServices`. It should:
   - Take one optional parameter: a filter for the service display name (a string to search for)
   - If no filter is given, return all running services
   - If a filter is given, return only running services whose name contains that string
   - Test it twice: once with no argument, once with a partial name like `"Windows"`

   > **Hint:** `Where-Object` can filter on any property. The `-like` operator supports wildcards: `$name -like "*Windows*"` matches anything containing the word Windows.

---

### Error handling

5. Create a script called `robustness_test.ps1`. It should attempt all three of the following operations, each wrapped in its own `try/catch`:
   - Read the last 5 entries from the Security event log
   - Read the last 5 entries from a log that does not exist (try `"FakeLog"`)
   - Get a process named `"this_process_does_not_exist"`

   For each attempt, print `[OK] ...` if it succeeded or `[ERROR] ...` followed by the error message if it failed. After all three attempts — whether they succeeded or failed — print `"All checks complete."`.

   The script must never crash.

   > **Hint:** inside a `catch` block, `$_` is the error object. `$_.Exception.Message` gives you the human-readable error text.

6. Take the `Test-ServiceStatus` function you wrote in task 2 and rewrite its error handling using `try/catch` instead of `-ErrorAction SilentlyContinue`. The external behaviour should be identical — it should still return a hashtable and never throw an error — but the error handling is now internal.

   > **Think about this:** when would you prefer `try/catch` over `-ErrorAction SilentlyContinue`? What can you do inside a `catch` block that you cannot do with `-ErrorAction`?

---

## Going further (bonus)

7. Extend `Test-ServiceStatus` to also check whether the service is set to start automatically. Add a third key to the returned hashtable: `StartType`. Research which property of a service object contains this information.

8. Write a function `Get-RecentErrors` that reads the **System** event log and returns only entries with level `Error` from the last 24 hours. Research how to filter `Get-WinEvent` using a hashtable with both a log name and a time filter (`StartTime`).

---

## Record your findings

Add to `ps-lab\notes.txt`:
- Which of your 3 function tests in task 2 returned "Not Found"?
- How many running services contain "Windows" in their name?
- Which operations in `robustness_test.ps1` succeeded and which failed?
