# Python Port Scanner

A simple Python port scanner that can scan a **single host** or an entire **network range (CIDR)**.

It supports:
- **TCP Connect scanning**
- **SYN stealth scanning**
- **Multithreaded network scanning**
- **Host discovery**
- **JSON reports**
- **CLI usage with argparse**
- **Interactive menu**

This tool is mainly designed for **learning networking and security concepts**.

---

# ✨ Features

- Scan a **single IP**
- Scan a **CIDR network**
- **TCP Connect scan**
- **SYN stealth scan** (requires root + Scapy)
- **Multithreading for faster scans**
- **Automatic logging**
- **JSON result export**

---

# ⚙️ Requirements

- Python **3.8+**

Optional dependency for SYN scans:

```bash
pip install scapy
or
pip install -r requirements.txt
```
SYN scan requires root privileges.

---

# 🚀 Usage
  **Interactive Mode**
  Run the program without arguments:
  ```bash
  python main.py
  ```
  You will see a menu:
  ```bash
  1 — Scan single IP (TCP Connect)
2 — Scan single IP (SYN stealth)
3 — Scan network CIDR (TCP Connect)
4 — Scan network CIDR (SYN stealth)
  ```
  Then enter the requested parameters.

---

# 💻 CLI Usage (Argparse) 
The scanner also supports command line usage. 
General syntax:
```bash
  python main.py COMMAND target [options]
  ```
  commands:
  ```bash
  ip       Scan a single IP address
network  Scan a CIDR network
  ```
  ## 🔍 Scan a Single IP 
  Default scan (ports 1–1024):
  ```bash
  python main.py ip 192.168.1.1
  ```
  Custom port range:
  ```bash
  python main.py ip 192.168.1.1 -sp 20 -ep 443
  ```
  SYN stealth scan:
  ```bash
  sudo python main.py ip 10.0.0.5 --syn
  ```
  ## 🌐 Scan a Network
  Scan an entire subnet:
  ```bash
  python main.py network 192.168.1.0/24
  ```
  Custom port range:
  ```bash
  python main.py network 192.168.1.0/24 -sp 22 -ep 443
  ```
  SYN scan with custom thread count:
  ```bash
  sudo python main.py network 10.0.0.0/24 --syn --workers 150
  ```
  ## 📊 Output
  Results are automatically saved.
  ```bash
  logs/
    scan_YYYYMMDD_HHMMSS.log

reports/
    scan_results.json
    open_ports.json
    network_scan_results.json
    network_open_ports.json
  ```
  Reports contain:

- scanned hosts

- port status

- detected service

---

# ⚠️ Disclaimer
This tool is for educational purposes and authorized security testing only.

Do not scan networks without permission.