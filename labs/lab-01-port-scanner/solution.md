# Lab 01 — Port Scanner: Solution Overview

This document explains one possible implementation (see `port_scanner.py`).

---

## Single-port scanning

- Create a TCP socket: `socket.socket(AF_INET, SOCK_STREAM)`
- Set a timeout
- Use `connect_ex((host, port))`:
  - `0` → success → port is **open**
  - Non-zero → connection failed → port likely **closed** or **filtered**

---

## Range scanning

- Parse `start` and `end` from a string like `1-1024`.
- Loop over each port in that range and reuse your `scan_port` function.
- Only print lines for ports that appear open.

---

## Banner grabbing

- After detecting an open port:
  - Attempt `recv(1024)` with a short timeout.
  - Trim and display the banner if present.
- This simulates how attackers fingerprint services and versions.

---

## Defensive takeaway

- If your local machine or lab VM has many unexpected open ports:
  - Review running services.
  - Use a firewall to restrict exposure.
- Regular internal scanning helps you detect “accidental” services before attackers do.

---

For the exact reference implementation, see the comments and logic in `port_scanner.py`. Feel free to modify or extend it (e.g., colored output, saving results to a file) as an extra exercise.
