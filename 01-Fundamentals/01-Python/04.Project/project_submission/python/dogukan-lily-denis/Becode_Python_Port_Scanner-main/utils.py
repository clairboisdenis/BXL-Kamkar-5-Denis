import logging
import json
from typing import Dict

logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────
# Services dictionary
# ─────────────────────────────────────────────


PORT_SERVICES: Dict[int, str] = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 111: "RCP Protocol", 139: "SMB (NetBIOS)",  143: "IMAP",
    443: "HTTPS", 445: "SMB", 902: "VMRC", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 6379: "Redis", 8080: "HTTP-Alt",
    8443: "HTTPS-Alt", 27017: "MongoDB"
}

# ─────────────────────────────────────────────
# JSON save — all ports
# ─────────────────────────────────────────────

def save_results_json(ip: str, results: Dict[int, str], filename: str = "scan_results.json"):
    """Sauvegarde tous les résultats avec l'IP dans un fichier JSON."""
    try:
        data = {"target_ip": ip, "ports": results}
        filepath = f"reports/{filename}"

        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)

        logger.info(f"[SAVE] Full results saved -> {filepath}")
        print(f"Full results saved to {filepath}")

    except IOError as e:
        logger.error(f"[SAVE] Failed to save {filename} — {e}")


def save_network_results_json(network: str, results: Dict[str, Dict[int, str]], filename: str = "network_scan_results.json"):
    """Sauvegarde les résultats d'un scan réseau dans un fichier JSON."""
    try:
        data = {"target_network": network, "hosts": results}
        filepath = f"reports/{filename}"

        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)

        logger.info(f"[SAVE] Network results saved -> {filepath} ({len(results)} host(s))")
        print(f"Network results saved to {filepath}")

    except IOError as e:
        logger.error(f"[SAVE] Failed to save network results {filename} — {e}")

# ─────────────────────────────────────────────
# JSON save — open ports only
# ─────────────────────────────────────────────

def save_open_ports_json(ip: str, results: Dict[int, str], filename: str = "open_ports.json"):
    """Sauvegarde uniquement les ports ouverts avec le nom du service."""
    try:
        open_ports = {
            port: {
                "status": status,
                "service": PORT_SERVICES.get(port, "Unknown")
            }
            for port, status in results.items()
            if status == "OPEN"
        }

        data = {"target_ip": ip, "open_ports": open_ports}
        filepath = f"reports/{filename}"

        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)

        logger.info(f"[SAVE] Open ports saved -> {filepath} ({len(open_ports)} open port(s))")
        print(f"Open ports saved to {filepath}")

    except IOError as e:
        logger.error(f"[SAVE] Failed to save open ports {filename} — {e}")


def save_network_open_ports_json(network: str, results: Dict[str, Dict[int, str]], filename: str = "network_open_ports.json"):
    """Sauvegarde uniquement les ports ouverts par IP pour un scan réseau."""
    try:
        filtered = {}

        for ip, ports in results.items():
            open_ports = {
                port: {
                    "status": status,
                    "service": PORT_SERVICES.get(port, "Unknown")
                }
                for port, status in ports.items()
                if status == "OPEN"
            }
            if open_ports:
                filtered[ip] = open_ports

        data = {"target_network": network, "hosts": filtered}
        filepath = f"reports/{filename}"

        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)

        logger.info(f"[SAVE] Network open ports saved -> {filepath} ({len(filtered)} host(s) with open ports)")
        print(f"Network open ports saved to {filepath}")

    except IOError as e:
        logger.error(f"[SAVE] Failed to save network open ports {filename} — {e}")
