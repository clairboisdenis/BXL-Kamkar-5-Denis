# Exercise 1 — Variables & Control Flow


> **How to work today:** instead of typing commands in the console, write every task as a `.ps1` file and run it. This is the real scripting workflow.

---

## Context

These tasks are short and deliberate. The goal is to practise the syntax before you tackle the larger project. When something is unclear, the theory in [README.md](../README.md) is your first stop — then `Get-Help`, then documentation.

Save all scripts in your `ps-lab` folder.

---

## Tasks

### Variables

1. Create a script called `variables.ps1` in your `ps-lab` folder. It should:
   - Store your machine's hostname in a variable — use the environment variable that holds it, do not hardcode the name as a string
   - Store a port number of your choice
   - Store a boolean that represents whether the machine is a server
   - Store an array of at least 3 service names
   - Store a hashtable representing a machine, with at least these keys: `Name`, `IP`, and `OS`
   - Print all of them using `Write-Host` and string interpolation

   Run the script and verify the output looks correct.

2. Extend `variables.ps1` to also:
   - Print the first element of your service names array
   - Print the `OS` value from your hashtable using both bracket notation (`$ht["key"]`) and dot notation (`$ht.Key`)
   - Print the number of items in your array

   > The theory section in [README.md](../README.md) shows the syntax for all of these.

---

### Control flow

3. Create a script called `service_check.ps1`. It should:
   - Get the current status of the Windows Defender service (service name: `WinDefend`)
   - Print `[OK] Defender is running` if it is running, or `[WARN] Defender is NOT running` if it is not

   > **Hint:** `Get-Service` returns an object. Its `Status` property tells you whether the service is running. Use an `if/else` to check it.

4. Extend `service_check.ps1` to loop over an array of 4 service names (choose any you saw in [CLI-Security_enumeration](../../CLI/exercises/03-security_enumeration.md)) and check each one. For each service, print its name and current status.

   Some services you check might not exist on your machine. Make sure your script handles that case gracefully — it should print an error message for that service instead of crashing.

   > **Hint:** `Get-Service` has an `-ErrorAction` parameter. What value makes it return nothing instead of throwing an error? Then check whether the result is empty.

5. Create a script called `port_classifier.ps1`. It should:
   - Have an array of ports to classify: `80, 443, 3389, 4444, 1337`
   - Have a second array of ports you consider risky: `4444, 1337, 31337, 5555, 9001`
   - Loop through the first array and print `[SAFE] Port X` or `[RISKY] Port X` depending on whether that port appears in the risky list

   > **Hint:** PowerShell has an operator that checks if a value exists in a collection. Research `-in` in the PowerShell documentation or in `Get-Help about_Comparison_Operators`.

---

### Combining it

6. Create a script called `user_report.ps1`. It should:
   - Get all local user accounts
   - Loop through each one and print the username and whether it is enabled or disabled
   - If a user is enabled but has **never had a password set** (the `PasswordLastSet` property is empty), print an additional warning for that account

   The output should be clear and readable. For example:
   ```
   Alice          [ENABLED]
   Bob            [ENABLED]  [WARN] No password ever set
   Guest          [DISABLED]
   ```
   The exact formatting is yours to decide.

   > **Hint:** to check if a property is empty or has no value, compare it to `$null`. For example: `if ($user.PasswordLastSet -eq $null)`.

---

## Record your findings

Add to `ps-lab\notes.txt`:
- Which of your 4 services from task 4 are currently running?
- Which ports from `port_classifier.ps1` are marked risky?
- Are any local user accounts enabled with no password ever set?
