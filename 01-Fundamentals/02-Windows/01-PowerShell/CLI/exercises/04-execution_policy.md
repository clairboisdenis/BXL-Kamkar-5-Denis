# Exercise 4 — Execution Policy & Environment Variables

---

## Context

Before you can run scripts tomorrow, you need to configure the execution policy. This exercise also introduces environment variables — system-wide values that you will use constantly to avoid hardcoding paths like `C:\Users\Alice` in your code.

---

## Tasks

### Execution policy

1. Check the current execution policy. There are multiple levels (scopes): Machine, User, Process. Find the parameter that shows you the policy at every scope.

2. Set the execution policy to `RemoteSigned` for the `CurrentUser` scope. Verify the change took effect.

3. Test the bypass. Create a file called `test.ps1` inside your `ps-lab` folder. A `.ps1` file is just a regular text file — the only difference is the extension, which tells Windows it contains PowerShell code. You can create it the same way you created `notes.txt` in Exercise 1. Write the following content into it:

   ```
   Write-Host "This script ran successfully"
   ```

   Now run it:
   ```powershell
   .\test.ps1
   ```

   It should work because you set `RemoteSigned`. Now imagine the policy were `Restricted` — an attacker could still run it by launching `powershell.exe` with a flag that bypasses the policy entirely. Research what that flag is and try it:

   ```powershell
   powershell.exe -ExecutionPolicy Bypass -File "$env:USERPROFILE\ps-lab\test.ps1"
   ```

   > **Think about this:** if any user (or attacker) who can run `powershell.exe` can bypass execution policy, what does execution policy actually protect against? 
   
   
   
   > **The answer**: accidental execution, not intentional attacks. The real defence is monitoring what PowerShell runs — which is what you will configure in the Active Directory module.

---

### Environment variables

Environment variables are named values available system-wide. Every process on the machine can read them. They are essential in scripts because they make your code portable — instead of hardcoding `C:\Users\Alice`, you use the variable that holds the current user's home path.

4. List all environment variables currently set on the machine. You already did this briefly during the PSDrives section of Exercise 1 — but you can also access them directly with the `$env:` prefix.

5. Print the values of these variables and note what each one contains:
   - `$env:USERNAME`
   - `$env:COMPUTERNAME`
   - `$env:USERPROFILE`
   - `$env:TEMP`
   - `$env:SYSTEMROOT`
   - `$env:PATH`

6. The `PATH` variable contains many directory paths separated by semicolons. Split it into individual entries and count how many there are.

   > **Hint:** strings in PowerShell have a `.Split()` method, or you can use the `-split` operator. Try `$env:PATH -split ";"`.

7. Create a new environment variable: `$env:MY_LAB = "PowerShell"`. Print it to confirm. Then close PowerShell entirely, reopen it, and try to print `$env:MY_LAB` again. Is it still there? What does this tell you about how session variables work versus permanently stored system variables?

---

## Record your findings

Add to `ps-lab\notes.txt`:

- What is the difference between `Restricted` and `RemoteSigned`?
- Why is execution policy not a real security boundary? What is the actual defense?
- What environment variable holds: (a) your home directory, (b) the Windows folder, (c) a temp folder you can write to?
- How many entries are in your PATH?
