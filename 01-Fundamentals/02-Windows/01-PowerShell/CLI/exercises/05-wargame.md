# Exercise 5 — Trial of Might: UnderTheWire

**Type:** Wargame — no guided instructions

---

## Context

[UnderTheWire](https://underthewire.tech/) is a wargame built specifically for PowerShell. Each level gives you a clue, and you use PowerShell to find the password to the next level. There are no hints beyond what the platform tells you.

This is unguided on purpose. You will need everything from today — `Get-Help`, `Get-Command`, the pipeline, file operations, and searching.

---

## Connect

```
Host:     century.underthewire.tech
Port:     22
User:     century1
Password: century1
```

To connect, open PowerShell and run:
```powershell
ssh century1@century.underthewire.tech
```


---

## Mission

Complete as many levels as possible. Write down the password for each level you solve.

---

## Deliverable

Create a file `<firstname_lastname>.txt` inside your `ps-lab` folder with one password per line:

```
century2_password
century3_password
...
```

Encrypt it with GPG before submitting:

**Installing GPG on Windows:** Download [Gpg4win](https://www.gpg4win.org/). After installation, `gpg` is available in PowerShell.

1. Generate a key pair: `gpg --full-generate-key`
2. Export your public key for your coach: `gpg --export --armor your@email.com > public_key.asc`
3. Import your coach's public key (they will provide it), then encrypt: `gpg --recipient coach@email.com --encrypt firstname_lastname.txt`
4. Push the `.gpg` file to your training GitHub repository.

> In real security work, sensitive data is always encrypted before sharing — even inside your own team. Start the habit now.

---

## Resources

- [UnderTheWire Century levels](https://underthewire.tech/century)
- `Get-Help <command> -Examples`
- Everything you learned today
