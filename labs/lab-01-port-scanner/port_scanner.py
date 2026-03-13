#!/usr/bin/env python3
"""
Lab 01 — Port Scanner (Preview)

Beginner-friendly Python script to scan TCP ports on a host.

Educational-use only:
- Use this script on localhost or systems you own/control.
- Do not scan random internet hosts without explicit permission.
"""

import argparse
import socket
from typing import Optional, Tuple

DEFAULT_TIMEOUT = 1.0  # seconds


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Simple TCP port scanner for local lab use."
    )
    parser.add_argument(
        "--host",
        required=True,
        help="Target host (IP or hostname). Use 127.0.0.1 for localhost.",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--port",
        type=int,
        help="Single TCP port to scan (e.g. 80).",
    )
    group.add_argument(
        "--port-range",
        help="Port range to scan (e.g. 1-1024).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help=f"Connection timeout in seconds (default: {DEFAULT_TIMEOUT}).",
    )
    return parser.parse_args()


def parse_port_range(port_range: str) -> Tuple[int, int]:
    """Parse a port range string like '1-1024' and return (start, end).

    Ensures start <= end and that ports are in the valid 1–65535 range.
    """
    try:
        start_str, end_str = port_range.split("-")
        start = int(start_str)
        end = int(end_str)
    except (ValueError, AttributeError):
        raise ValueError("Invalid port range format. Use e.g. '1-1024'.")

    if start < 1 or end > 65535 or start > end:
        raise ValueError("Port range must be between 1 and 65535 with start <= end.")

    return start, end


def scan_port(host: str, port: int, timeout: float) -> bool:
    """Attempt to connect to (host, port) using TCP.

    Returns:
        True if the port appears open, False otherwise.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            return result == 0
    except socket.error as exc:
        print(f"[!] Socket error on {host}:{port} -> {exc}")
        return False


def grab_banner(host: str, port: int, timeout: float) -> Optional[str]:
    """Attempt to read a short banner from an open port.

    Not all services will return a banner; this may return None.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            if result != 0:
                return None
            try:
                data = sock.recv(1024)
                if not data:
                    return None
                return data.decode(errors="ignore").strip()
            except socket.timeout:
                return None
    except socket.error:
        return None


def main() -> None:
    args = parse_args()
    host = args.host
    timeout = args.timeout

    try:
        # Fail fast if the host cannot be resolved.
        socket.gethostbyname(host)
    except socket.gaierror:
        print(f"[!] Could not resolve host: {host}")
        return

    try:
        if args.port is not None:
            # Single-port scan
            is_open = scan_port(host, args.port, timeout)
            if is_open:
                print(f"{args.port}/tcp open")
                banner = grab_banner(host, args.port, timeout)
                if banner:
                    print(f"  Banner: {banner[:80]}")
            else:
                print(f"{args.port}/tcp closed or filtered")
        else:
            # Range scan
            start, end = parse_port_range(args.port_range)
            print(f"[*] Scanning {host} ports {start}-{end} (tcp)")
            for port in range(start, end + 1):
                is_open = scan_port(host, port, timeout)
                if not is_open:
                    continue
                line = f"{port}/tcp open"
                banner = grab_banner(host, port, timeout)
                if banner:
                    line += f"  |  {banner[:80]}"
                print(line)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")


if __name__ == "__main__":
    main()
