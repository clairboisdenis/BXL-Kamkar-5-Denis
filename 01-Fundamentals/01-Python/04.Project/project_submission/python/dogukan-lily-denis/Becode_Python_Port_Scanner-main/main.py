import logging
import os
from utils import *
from cli import build_parser
from datetime import datetime
from scanner import scan_single_ip,scan_network,SCAPY_AVAILABLE,syn_scan_ports,scan_ports
# ─────────────────────────────────────────────
# Logging setup
# ─────────────────────────────────────────────

os.makedirs("logs", exist_ok=True)
os.makedirs("reports", exist_ok=True)

log_filename = f"logs/scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(log_filename),      # Everything logged to file
        logging.StreamHandler()                 # WARNING+ displayed in terminal
    ]
)

# Filter to only show WARNING+ in terminal (avoid spamming the console)
logging.getLogger().handlers[1].setLevel(logging.WARNING)

logger = logging.getLogger(__name__)

# ─────────────────────────────────────────────
# Interactive menu (fallback when no args given)
# ─────────────────────────────────────────────

def interactive_menu():
    """
    Display an interactive text menu when no CLI arguments are provided.

    Prompts the user to choose a scan mode and enter required parameters
    (target IP or network, port range, optional worker count).
    Handles invalid input, value errors, and keyboard interrupts.
    """
    try:
        print("\n┌─────────────────────────────────────────┐")
        print("│         PORT SCANNER — Main Menu        │")
        print("├─────────────────────────────────────────┤")
        print("│  1 — Scan single IP    (TCP Connect)    │")
        print("│  2 — Scan single IP    (SYN stealth)    │")
        print("│  3 — Scan network CIDR (TCP Connect)    │")
        print("│  4 — Scan network CIDR (SYN stealth)    │")
        print("└─────────────────────────────────────────┘")
        print("  Tip: run with --help for direct CLI usage\n")

        choice = input("Choose option [1-4]: ").strip()
        logger.info(f"[MENU] Option selected: {choice}")

        if choice in ("1", "2"):
            use_syn = (choice == "2")

            if use_syn and not SCAPY_AVAILABLE:
                logger.error("[MENU] SYN option selected but Scapy is not available")
                print("[ERROR] Scapy not installed. Run: pip install scapy")
                return
            
            target_ip: str = input("Target IP: ").strip()
            start_port: int = int(input("Start port: "))
            end_port: int = int(input("End port: "))

            scan_single_ip(target_ip=target_ip,start_port=start_port,end_port=end_port,use_syn=use_syn)

        elif choice in ("3", "4"):
            use_syn = (choice == "4")

            if use_syn and not SCAPY_AVAILABLE:
                logger.error("[MENU] SYN network option selected but Scapy is not available")
                print("[ERROR] Scapy not installed. Run: pip install scapy")
                return

            network    = input("  Network (e.g. 192.168.0.0/24) : ").strip()
            start_port = int(input("  Start port                     : "))
            end_port   = int(input("  End port                       : "))
            workers    = input("  Max workers [default: 100]     : ").strip()
            workers    = int(workers) if workers else 100

            scan_network(network, start_port, end_port, max_workers=workers, use_syn=use_syn)

        else:
            logger.warning(f"[MENU] Invalid option entered: '{choice}'")
            print("Invalid option. Please choose 1, 2, 3 or 4.")

    except ValueError as e:
        logger.error(f"[INPUT] Invalid value — {e}")
        print(f"Invalid input: {e}")

    except KeyboardInterrupt:
        logger.warning("[INTERRUPT] Scan interrupted by user")
        print("\nScan interrupted by user.")

# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────

def main():
    """
    Entry point for the port scanner.

    Parses CLI arguments via argparse. If a subcommand is provided, the scan
    runs directly in non-interactive mode. If no arguments are given, falls
    back to the interactive menu.

    CLI usage:
        python main.py ip <IP> [-sp N] [-ep N] [--syn]
        python main.py network <CIDR> [-sp N] [-ep N] [--syn] [-w N]

    Interactive usage:
        python main.py

    Raises:
        KeyboardInterrupt: Caught if the user interrupts the scan with Ctrl+C.
    """
    logger.info(f"[START] Port scanner started — log: {log_filename}")

    parser = build_parser()
    args   = parser.parse_args()

    try:
        # ── No subcommand → interactive menu ─────────────────────────────────
        if args.command is None:
            interactive_menu()

        # ── Subcommand: ip ────────────────────────────────────────────────────
        elif args.command == "ip":
            if args.syn and not SCAPY_AVAILABLE:
                logger.error("[CLI] --syn requested but Scapy is not available")
                print("[ERROR] Scapy not installed. Run: pip install scapy")
                return
            
            use_syn = True if args.syn else False

            scan_single_ip(target_ip=args.target,start_port=args.start_port,end_port=args.end_port,use_syn=use_syn)
            

        # ── Subcommand: network ───────────────────────────────────────────────
        elif args.command == "network":
            if args.syn and not SCAPY_AVAILABLE:
                logger.error("[CLI] --syn requested but Scapy is not available")
                print("[ERROR] Scapy not installed. Run: pip install scapy")
                return

            scan_network(
                args.target,
                args.start_port,
                args.end_port,
                max_workers=args.workers,
                use_syn=args.syn
            )

    except KeyboardInterrupt:
        logger.warning("[INTERRUPT] Scan interrupted by user")
        print("\nScan interrupted by user.")

    finally:
        logger.info(f"[END] Session ended — logs available in {log_filename}")


if __name__ == "__main__":
    main()