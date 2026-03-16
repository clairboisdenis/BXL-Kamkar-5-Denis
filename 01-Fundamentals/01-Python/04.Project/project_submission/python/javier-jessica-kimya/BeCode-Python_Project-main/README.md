#  Python Port Scanner

A simple and lightweight **Port Scanner written in Python** that scans a target host for open ports. This project is designed for learning basic **network security, socket programming, and multithreading** in Python.

> ⚠️ This tool is intended **for educational and authorized security testing only**. Do not scan systems without permission.

---

##  Features

- Scan a **single host** for open ports  
- Custom **port range scanning**  
- Fast scanning using **multithreading**  
- Clear output showing **open and closed ports**  
- Lightweight with **no external dependencies**

---

##  Requirements

- Python **3.8+**
- Works on **Windows, Linux, and macOS**


---

##  Installation

Clone the repository:

```bash
git clone https://github.com/JMGLT/BeCode-Python_Project.git
```

Navigate to the project folder:

```bash
cd python-port-scanner
```

---

##  How It Works

The scanner:

1. Resolves the target domain to an IP address.
2. Iterates through a range of ports.
3. Attempts to connect to each port using a **TCP socket**.
4. Reports ports where the connection succeeds as **open**.

---

