import argparse

# ─────────────────────────────────────────────
# Argparse — CLI argument parser
# ─────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    """
    Build and return the argparse CLI argument parser.

    Defines two subcommands:
        ip      — scan a single IP address.
        network — scan all hosts in a CIDR range.

    Shared optional arguments (available on both subcommands):
        --start-port / -sp  : First port to scan (default: 1).
        --end-port   / -ep  : Last port to scan  (default: 1024).
        --syn        / -S   : Use SYN stealth scan instead of TCP Connect.
        --workers    / -w   : Max concurrent threads for network scan (default: 100).

    Returns:
        argparse.ArgumentParser: Fully configured parser ready to call .parse_args() on.
    """
    parser = argparse.ArgumentParser(
        prog="main.py",
        description=(
            "┌─────────────────────────────────────────┐\n"
            "│            PORT SCANNER v1.0            │\n"
            "│  TCP Connect & SYN stealth scan tool    │\n"
            "└─────────────────────────────────────────┘\n"
            "\nRun without arguments to launch the interactive menu."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "CLI usage:\n"
            "   python main.py ip <IP> [-sp N] [-ep N] [--syn]\n"
            "   python main.py network <CIDR> [-sp N] [-ep N] [--syn] [-w N]\n"
            "Examples:\n"
            "  python main.py                                         # interactive menu\n"
            "  python main.py ip 192.168.1.1                         # TCP scan, ports 1-1024\n"
            "  python main.py ip 192.168.1.1 -sp 20 -ep 443         # custom port range\n"
            "  sudo python main.py ip 10.0.0.5 --syn                 # SYN stealth scan\n"
            "  python main.py network 192.168.1.0/24                 # scan full subnet\n"
            "  sudo python main.py network 10.0.0.0/24 --syn -w 150  # SYN + 150 threads\n"
        )
    )

    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND")

    # ── Shared arguments (reused by both subcommands) ─────────────────────────
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument(
        "--start-port", "-sp",
        type=int,
        default=1,
        metavar="PORT",
        help="First port to scan (default: 1)"
    )
    shared.add_argument(
        "--end-port", "-ep",
        type=int,
        default=1024,
        metavar="PORT",
        help="Last port to scan, inclusive (default: 1024)"
    )
    shared.add_argument(
        "--syn", "-S",
        action="store_true",
        help="Use SYN stealth scan instead of TCP Connect (requires root + scapy)"
    )
    shared.add_argument(
        "--workers", "-w",
        type=int,
        default=100,
        metavar="N",
        help="Max concurrent threads for network scan (default: 100)"
    )

    # ── Subcommand: ip ────────────────────────────────────────────────────────
    ip_parser = subparsers.add_parser(
        "ip",
        parents=[shared],
        help="Scan a single IP address",
        description="Scan a single target IP address over a given port range.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python main.py ip 192.168.1.1\n"
            "  python main.py ip 192.168.1.1 -sp 1 -ep 443\n"
            "  sudo python main.py ip 10.0.0.5 --syn\n"
        )
    )
    ip_parser.add_argument(
        "target",
        type=str,
        metavar="IP",
        help="Target IP address to scan (e.g. 192.168.1.1)"
    )

    # ── Subcommand: network ───────────────────────────────────────────────────
    net_parser = subparsers.add_parser(
        "network",
        parents=[shared],
        help="Scan all hosts in a CIDR network range",
        description=(
            "Scan all live hosts in a CIDR network over a given port range.\n"
            "Hosts are first checked via TCP ping (ports 80, 443, 22).\n"
            "Active hosts are then scanned concurrently using multithreading."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python main.py network 192.168.1.0/24\n"
            "  python main.py network 192.168.1.0/24 -sp 22 -ep 443\n"
            "  sudo python main.py network 10.0.0.0/24 --syn --workers 150\n"
        )
    )
    net_parser.add_argument(
        "target",
        type=str,
        metavar="NETWORK",
        help="CIDR network to scan (e.g. 192.168.1.0/24)"
    )

    return parser