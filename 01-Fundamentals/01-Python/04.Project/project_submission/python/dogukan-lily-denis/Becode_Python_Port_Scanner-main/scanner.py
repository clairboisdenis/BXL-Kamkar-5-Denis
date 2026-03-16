import ipaddress
import threading
import logging
import socket
from utils import *
from concurrent.futures import ThreadPoolExecutor
from typing import Dict
from scapy.all import IP, TCP, sr1, conf as scapy_conf
try:
    from scapy.all import IP, TCP, sr1, conf as scapy_conf
    SCAPY_AVAILABLE = True
except ImportError:
    SCAPY_AVAILABLE = False

logger = logging.getLogger(__name__)

def scan_port(ip: str, port: int, timeout: float = 0.1) -> str:
    """Scan port via TCP connect and return the statuts"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((ip, port))
            status = "OPEN" if result == 0 else "CLOSED"
            logger.debug(f"[TCP] {ip}:{port} -> {status}")
            return status

    except socket.timeout:
        logger.debug(f"[TCP] {ip}:{port} -> FILTERED (timeout)")
        return "FILTERED"

    except socket.gaierror as e:
        logger.warning(f"[TCP] {ip}:{port} -> INVALID HOST — {e}")
        return "INVALID HOST"

    except Exception as e:
        logger.error(f"[TCP] {ip}:{port} -> ERROR — {e}")
        return "ERROR"


def scan_ports(ip: str, start_port: int, end_port: int) -> Dict[int, str]:
    """Scan a range of ports via TCP connect and return their results"""
    logger.info(f"[TCP SCAN] Starting scan {ip} ports {start_port}->{end_port}")
    results: Dict[int, str] = {}

    for port in range(start_port, end_port + 1):
        status = scan_port(ip, port)
        results[port] = status
        print(f"  Port {port}: {status}")

    open_count = sum(1 for s in results.values() if s == "OPEN")
    logger.info(f"[TCP SCAN] Scan complete {ip} — {open_count} open port(s) out of {end_port - start_port + 1} scanned")
    return results

# ─────────────────────────────────────────────
# SYN scan (stealth mode, requires root + scapy)
# ─────────────────────────────────────────────

def syn_scan_port(ip: str, port: int, timeout: float = 1.0) -> str:
    """
    SYN scan (half-open) on a port via a manually forged packet

    Sequence:
        → SYN
        ← SYN-ACK  →  port OPEN  (RST is responded to in order not to establish the connection)
        ← RST/ACK  →  port CLOSED
        ← (nothing)   →  port FILTERED
    """
    if not SCAPY_AVAILABLE:
        logger.error("[SYN] Scapy not available — cannot run SYN scan")
        print("[ERROR] Scapy not installed. Run: pip install scapy")
        return "ERROR"

    scapy_conf.verb = 0  # Silence scapy

    try:
        # Craft the IP / TCP packet with SYN flag
        packet = IP(dst=ip) / TCP(dport=port, flags="S")
        response = sr1(packet, timeout=timeout)

        if response is None:
            logger.debug(f"[SYN] {ip}:{port} -> FILTERED (no response)")
            return "FILTERED"

        if response.haslayer(TCP):
            flags = response[TCP].flags

            if flags == "SA":  # SYN-ACK -> port open
                # Send RST to avoid completing the handshake
                rst_packet = IP(dst=ip) / TCP(dport=port, flags="R")
                sr1(rst_packet, timeout=1)
                logger.debug(f"[SYN] {ip}:{port} -> OPEN (SYN-ACK received, RST sent)")
                return "OPEN"

            elif flags in ("RA", "R"):  # RST or RST-ACK -> port closed
                logger.debug(f"[SYN] {ip}:{port} -> CLOSED (RST received)")
                return "CLOSED"

    except Exception as e:
        logger.error(f"[SYN] {ip}:{port} -> ERROR during scan — {e}")
        return "ERROR"

    logger.debug(f"[SYN] {ip}:{port} -> FILTERED (unexpected response)")
    return "FILTERED"


def syn_scan_ports(ip: str, start_port: int, end_port: int) -> Dict[int, str]:
    """Scan a range of ports via SYN scan"""
    logger.info(f"[SYN SCAN] Starting scan {ip} ports {start_port}->{end_port}")
    results: Dict[int, str] = {}

    for port in range(start_port, end_port + 1):
        status = syn_scan_port(ip, port)
        results[port] = status
        print(f"  Port {port}: {status}")

    open_count = sum(1 for s in results.values() if s == "OPEN")
    logger.info(f"[SYN SCAN] Scan complete {ip} — {open_count} open port(s) out of {end_port - start_port + 1} scanned")
    return results

# ─────────────────────────────────────────────
# Single IP scan
# ─────────────────────────────────────────────

def scan_single_ip(target_ip:str,start_port:int,end_port:int,use_syn: bool = False):
    """Scan a single IP within the specified range using SYN mode if use_syn is True; otherwise, perform a standard TCP scan."""


    scan_mode = "SYN" if use_syn else "TCP Connect"
    logger.info(f"[SESSION] Single IP scan started — target: {target_ip} | ports: {start_port}->{end_port} | mode: {scan_mode}")

    if use_syn:
        print("\n[SYN SCAN] Stealth scan running (root required)...")
        results = syn_scan_ports(target_ip, start_port, end_port)
    else:
        print("\n[TCP CONNECT SCAN] Scan running...")
        results = scan_ports(target_ip, start_port, end_port)

    save_results_json(target_ip, results)
    save_open_ports_json(target_ip, results)

    logger.info(f"[SESSION] Single IP scan complete — {target_ip}")

# ─────────────────────────────────────────────
# Network scan (CIDR) with multithreading
# ─────────────────────────────────────────────

def scan_network(network: str, start_port: int, end_port: int, max_workers: int = 100, use_syn: bool = False) -> Dict[str, Dict[int, str]]:
    """Scan all hosts on a CIDR network on a range of ports with multithreading"""
    all_results: Dict[str, Dict[int, str]] = {}
    lock = threading.Lock()

    try:
        net = ipaddress.ip_network(network, strict=False)
    except ValueError as e:
        logger.error(f"[NETWORK] Invalid network '{network}' — {e}")
        print(f"Invalid network: {e}")
        return all_results

    hosts = list(net.hosts())
    scan_mode = "SYN" if use_syn else "TCP Connect"

    logger.info(f"[SESSION] Network scan started — network: {network} | {len(hosts)} hosts | ports: {start_port}->{end_port} | workers: {max_workers} | mode: {scan_mode}")
    print(f"\n{len(hosts)} hosts to scan on {network}")
    print(f"Ports: {start_port} -> {end_port} | Workers: {max_workers} | Mode: {scan_mode}\n")

    def scan_host(host):
        ip = str(host)
        print(f"\n--- Checking {ip} ---", end=" ", flush=True)

        is_alive = is_host_alive(ip=ip) # TCP ping on common ports (80, 443, 22)
        if not is_alive:
            logger.debug(f"[HOST CHECK] {ip} INACTIVE — skipped")
            return
        
        print(f"--- Scanning ports on {ip} ---")
        #host alive
        if use_syn:
            results = syn_scan_ports(ip, start_port, end_port)
        else:
            results = scan_ports(ip, start_port, end_port)

        with lock:
            all_results[ip] = results

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        executor.map(scan_host, hosts)

    active_hosts = len(all_results)
    total_open = sum(
        sum(1 for s in ports.values() if s == "OPEN")
        for ports in all_results.values()
    )
    logger.info(f"[SESSION] Network scan complete — {active_hosts}/{len(hosts)} active hosts | {total_open} open port(s) total")

    save_network_results_json(network, all_results)
    save_network_open_ports_json(network, all_results)
    return all_results

def is_host_alive(ip: str, timeout: float = 0.5) -> bool:
    """TCP ping on common ports (80, 443, 22) to check if host alive"""
    common_ports = [80, 443, 22] 
    for port in common_ports: 
        try: 
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: 
                s.settimeout(timeout) 
                result = s.connect_ex((ip, port)) 
                if result == 0: 
                    logger.debug(f"[HOST CHECK] {ip} ALIVE (port {port} responding)")
                    return True 
        except Exception as e:
            logger.debug(f"[HOST CHECK] {ip}:{port} — exception: {e}") 
            pass 
    return False
