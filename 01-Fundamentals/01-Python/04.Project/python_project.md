# Python Project — Network & Port Scanner

- **Duration:** `4 days`
- **Challenge Type:** `Team (3 people)`
- **Deliverable:** `GitHub repository + Written reports`

---

## Context

You have completed the Python curriculum and the Networking module. Now it is time to put everything together.

In this project, your team will build a **Network & Port Scanner** — a tool used daily by security analysts and penetration testers to discover hosts on a network and identify which services are exposed.

Before writing a single line of code, you will first **observe** what port scanning looks like at the network level using Wireshark. This is intentional. Understanding what your tool does to the network is as important as building it.

---

## Lab Setup

Before anything else, you need to build your isolated lab environment. All scanning and testing must happen **inside this lab only** — never on the internet or on a network you do not own.

### What You Need

- **Two virtual machines (or only one if you can execute script on your host machine):**
  - **Your scanner machine** — any machine with Python 3 installed is enough. You can use a simple **Ubuntu Desktop** VM, or even run your scanner directly from your host machine if your setup allows it. No need for a specialized distro at this stage.
  - **(Most Important one)A vulnerable target machine** — an intentionally vulnerable VM with many open ports and services for your scanner to discover. See options below.

### Choosing a Hypervisor

| Your machine | Recommended hypervisor |
|---|---|
| Windows / Linux (x86/x64) | **VirtualBox** (free) — [virtualbox.org](https://www.virtualbox.org/) |
| macOS Intel | **VirtualBox** (free) — [virtualbox.org](https://www.virtualbox.org/) |
| macOS Apple Silicon (M1/M2/M3/M4) | **UTM** (free) — [mac.getutm.app](https://mac.getutm.app/) (For this lab it's mandatory to use UTM because you need to emulate a x86 environnement for the vulnerable target machine but for other VM you can use VMWare or if you are rich Paralells)|
| Windows ARM | **VirtualBox 7+** has experimental ARM support, but **UTM via QEMU** is more stable |

> ⚠️ **ARM users (Apple Silicon / Windows ARM):** Most vulnerable VMs on VulnHub and Metasploitable 2 are built for x86/x64. They will still run on ARM via emulation, but performance will be slower. **UTM** handles this transparently — when you import an x86 VM it automatically emulates the architecture. Expect slower boot times; the lab will still work fine for this project.

### Target VM Options

Pick one of the following. All are free and designed for this kind of practice.

| VM | Download | Why It's Good for This Project |
|----|----------|-------------------------------|
| **Metasploitable 2** | [sourceforge.net](https://sourceforge.net/projects/metasploitable/) | The classic beginner target — dozens of intentionally open ports and services, perfect for port scanning practice |
| **Kioptrix Level 1** | [vulnhub.com](https://www.vulnhub.com/entry/kioptrix-level-1-1,22/) | Lightweight, simple, multiple open services — a good alternative if Metasploitable is too heavy |
| **Basic Pentesting: 1** | [vulnhub.com](https://www.vulnhub.com/entry/basic-pentesting-1,216/) | Beginner-friendly with several discoverable services |

> 💡 **Recommendation:** Start with **Metasploitable 2**. It has the most open ports which makes it the most interesting target for a port scanner.

### Network Configuration

Both VMs must be on the **same isolated network** so they can reach each other but cannot reach the internet.

**On VirtualBox:**
1. Select your scanner VM → **Settings → Network**
2. Set **Adapter 1** to: `Internal Network`
3. Give the network a name, e.g. `lab-net`
4. Repeat the exact same steps for your target VM — use the **same network name** `lab-net`

**On UTM (Apple Silicon / ARM):**
1. Select your scanner VM → **Edit** → **Network**
2. Set the network mode to: `Host Only`
3. Repeat the same for your target VM
4. Both VMs will share a private host-only network and can reach each other

> Host-only in UTM creates a private network between your VMs and your Mac. They cannot reach the internet through this adapter, which is what we want.
> Don't take this for truth, every environment is different, if it doesn't work you will have to do some research.

### Verify Connectivity

1. Boot both VMs (Or just the vulnerable target VM)
2. On your target VM, find its IP: `ifconfig`
3. Ping the target from your scanner: `ping <target-ip>`

If you get a response, your lab is ready.

> 💡 Default credentials for Metasploitable 2: `msfadmin` / `msfadmin`

---

## Phase 1 — Observe Before You Build

Before writing any code, use **[Wireshark](https://www.wireshark.org)** to capture and analyze what port scanning looks like at the network level. This will help you understand what your Python tool will need to replicate.

**[Quick tutorial on How to use Wireshark](https://www.varonis.com/blog/how-to-use-wireshark)**
**[More advanced tutorial](https://hackertarget.com/wireshark-tutorial-and-cheat-sheet/)**

> If you have never use Wireshark for the project purpose I suggest to check the Quick tutorial to have the basic.
> It's just a sample of ressource. You don't have to read it, it's just a recommendation.

**Steps:**

1. On your Kali VM, open Wireshark and start capturing on the `eth0` (or relevant) interface
2. Run `nmap -sn 192.168.x.0/24` (host discovery) and observe the traffic
3. Run `nmap -p 1-100 <metasploitable-ip>` (port scan) and observe the traffic
4. Stop the capture and answer the following questions — your answers will go into your Design Report:
   - What protocol is used for host discovery? What does the traffic look like?
   - What does a connection attempt to an **open** port look like? (Look at the TCP handshake)
   - What does a connection attempt to a **closed** port look like? How is it different?
   - Can you spot the scanning pattern? What makes it recognizable as a scan?

Include **at least one annotated Wireshark screenshot** in your reports showing the difference between an open and a closed port.

---

## Phase 2 — Build the Scanner

### Skills Being Applied

This project directly draws on:

- **Loops & Collections** — iterating over IP ranges and port lists, storing results
- **Functions & Typing** — clean, reusable, type-hinted code
- **Exception Handling** — timeouts, unreachable hosts, invalid input
- **File Handling** — saving scan results to a file
- **Networking knowledge** — knowing *what* you are sending and *why*
- **Scan's Type** - knowing the different type of scan what's the difference between them

---

### MUST-HAVE

1. Write a Python port scanner that:
   - Accepts a target IP and a port range as input
   - Reports each port as `OPEN`, `CLOSED`, or `FILTERED`
   - Saves results to a file (`.txt`, `.json`, or `.csv`)

2. Write a **Design Report** covering:
   - How your code is structured and why
   - Which libraries you used and what they do
   - What your Wireshark observations taught you before building

3. Write a **Testing Report** — document how you tested the tool and what the results were (open ports, closed ports, edge cases)

4. Write an **Ethics & Detection Report** covering:
   - Where and on what you tested (confirm lab-only)
   - What port scanning looks like from the defender's perspective (reference your Wireshark captures)
   - Why authorization matters before running any scanner

---

### NICE-TO-HAVE

- Create your own **packet** from scratch to do a real **SYN scan**.
- Add **threading** — scan multiple ports concurrently to improve speed
- Add **rate limiting** — a configurable delay between scan attempts
- Add **service name mapping** — display the common service name next to the port (port 22 → SSH)
- Add a proper **CLI interface** using `argparse`
- Add **logging** using Python's `logging` module

---

## Deliverables

- A clean GitHub repository with a `README.md`, working code, and a `/reports` folder
- Be ready to explain any part of your code

---

> ⚠️ All testing must be done **exclusively inside your lab VMs** on the isolated internal network.
> Scanning any IP address you do not own is illegal.
