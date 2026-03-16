# PowerShell — Day 2: Scripting

---

## What you will be able to do at the end

- Write PowerShell scripts using variables, control flow, and functions
- Loop over collections and make decisions programmatically
- Handle errors so your scripts never crash mid-run
- Build a working system audit tool and save its output to a report file

---

## Theory

### Section 0: From commands to scripts

Before you ran commands one at a time in the console. Now you write `.ps1` files — plain text files containing PowerShell code — that you can run, re-run, and share.

A `.ps1` file is just a text file. You can create and edit it with any text editor, or use `Set-Content` / `Add-Content` as you already did in CLI module. To run it:

```powershell
.\my_script.ps1
```

The `.\` prefix is required. Without it, PowerShell will not find the script even if you are in the right folder — this is deliberate: PowerShell never searches the current directory for executables by default, unlike some other environments.

> You already configured the execution policy in [CLI-Execution_Policy](../CLI/exercises/04-execution_policy.md). Make sure it is still set to `RemoteSigned` before you start — check with `Get-ExecutionPolicy`.

---

### Section 1: Variables

Variables start with `$`. PowerShell infers the type automatically.

```powershell
$hostname  = "SERVER01"    # String
$port      = 443            # Integer
$isEnabled = $true          # Boolean — note: $true and $false (not True/False like Python)
```

**Arrays** hold ordered lists of values:

```powershell
$services = @("WinDefend", "Spooler", "wuauserv")

$services[0]       # First element: "WinDefend"
$services.Count    # Number of elements: 3
```

**Hashtables** hold key-value pairs — the equivalent of Python dictionaries:

```powershell
$server = @{
    Name    = "DC01"
    IP      = "192.168.1.10"
    Port    = 445
}

$server["Name"]   # "DC01" — bracket access
$server.IP        # "192.168.1.10" — dot access (both work)
```

**String interpolation** works inside double quotes. To embed an expression (not just a variable), wrap it in `$()`:

```powershell
$user = "Alice"
Write-Host "Hello, $user"                               # Hello, Alice
Write-Host "Hello, $($user.ToUpper())"                  # Hello, ALICE
Write-Host "Today is $(Get-Date -Format 'yyyy-MM-dd')"  # Today is 2024-11-01
```

Single-quoted strings never interpolate — `'Hello, $user'` prints literally as `Hello, $user`.

**Comparison with Python:**

| Python | PowerShell | Notes |
|---|---|---|
| `name = "Alice"` | `$name = "Alice"` | |
| `is_admin = True` | `$isAdmin = $true` | lowercase `$true`/`$false` |
| `items = [80, 443]` | `$items = @(80, 443)` | `@()` syntax |
| `config = {"key": "val"}` | `$config = @{Key = "val"}` | `@{}` syntax |
| `f"Hello {name}"` | `"Hello $name"` | natural interpolation |
| `len(items)` | `$items.Count` | property, not a function |
| `items[0]` | `$items[0]` | same |

---

### Section 2: Control flow

**If / ElseIf / Else**

PowerShell uses named comparison operators instead of symbols:

| Python | PowerShell | Meaning |
|---|---|---|
| `==` | `-eq` | Equal |
| `!=` | `-ne` | Not equal |
| `>` | `-gt` | Greater than |
| `<` | `-lt` | Less than |
| `>=` | `-ge` | Greater than or equal |
| `<=` | `-le` | Less than or equal |
| `and` | `-and` | Logical AND |
| `or` | `-or` | Logical OR |
| `not` | `-not` | Logical NOT |
| `x in list` | `$x -in $list` | Value exists in collection |

```powershell
$score = 85

if ($score -ge 90) {
    Write-Host "Excellent"
} elseif ($score -ge 70) {
    Write-Host "Good"
} else {
    Write-Host "Keep practicing"
}
```

**Foreach** — loop over a collection:

```powershell
$services = @("WinDefend", "Spooler", "wuauserv")

foreach ($svc in $services) {
    Write-Host "Checking: $svc"
}
```

The loop variable (`$svc` here) holds one item per iteration — equivalent to Python's `for svc in services`.

---

### Section 3: Functions

A function packages logic under a reusable name. Parameters go in a `param()` block:

```powershell
function Test-ServiceStatus {
    param(
        [string]$ServiceName    # The parameter. [string] is the type.
    )

    $svc = Get-Service -Name $ServiceName -ErrorAction SilentlyContinue

    if ($svc) {
        Write-Host "$ServiceName is $($svc.Status)"
    } else {
        Write-Host "$ServiceName was not found"
    }
}

# Call it:
Test-ServiceStatus -ServiceName "WinDefend"
Test-ServiceStatus -ServiceName "Spooler"
```

Key points:
- Parameter types (`[string]`, `[int]`, `[bool]`) are optional but recommended
- Parameters can have default values: `[string]$Name = "default"`
- A function returns the last value that was evaluated — or use `return` explicitly
- **Define functions before you call them** — put them at the top of your script

---

### Section 4: Error handling

A script that crashes halfway through is worse than no script at all — it leaves incomplete results with no indication of what worked. Use `try / catch` to handle errors gracefully:

```powershell
try {
    $events = Get-WinEvent -LogName "Security" -MaxEvents 10
    Write-Host "[OK] Retrieved $($events.Count) events"
}
catch {
    # $_ inside catch is the error object — different from the pipeline $_ !
    Write-Host "[ERROR] Could not read Security log: $($_.Exception.Message)"
}
```

The `catch` block only runs if something inside `try` threw an error. Your script continues after the catch block regardless.

For quick suppression on a single command — when you just want "nothing" instead of an error — use `-ErrorAction SilentlyContinue`:

```powershell
$proc = Get-Process -Name "notepad" -ErrorAction SilentlyContinue
if ($proc) { Write-Host "Notepad is running" }
else       { Write-Host "Notepad is not running" }
```

---

### Section 5: Writing output to files

You already used `Set-Content` and `Add-Content` in previous exercices. Today you will use them inside scripts to build reports:

```powershell
# Create / overwrite a file:
"=== AUDIT REPORT ===" | Set-Content -Path "$env:USERPROFILE\ps-lab\report.txt"

# Append lines:
"Computer: $env:COMPUTERNAME" | Add-Content -Path "$env:USERPROFILE\ps-lab\report.txt"
"Date: $(Get-Date -Format 'yyyy-MM-dd')" | Add-Content -Path "$env:USERPROFILE\ps-lab\report.txt"
```

You can also write multiple lines at once by passing an array:

```powershell
@(
    "=== SECTION 1 ===",
    "Computer: $env:COMPUTERNAME",
    "OS: $((Get-ComputerInfo).OsName)"
) | Add-Content -Path "$env:USERPROFILE\ps-lab\report.txt"
```

---

## Exercises

1. [Variables & Control Flow](./exercises/01-variables_controlflow.md) 
2. [Functions & Error Handling](./exercises/02-functions_errors.md)
3. [Mini-Project: System Audit Script](./exercises/03-audit_project.md) 

---

## Reference

- `Get-Help <cmdlet> -Examples` — always the first stop
- [Microsoft PowerShell Documentation](https://docs.microsoft.com/en-us/powershell/)
- [SS64 PowerShell Reference](https://ss64.com/ps/)
