# Lab 01 — Port Scanner (Python)

**Difficulty:** Beginner  
**Estimated time:** 20–30 minutes  

---

## Objective

Build a simple TCP port scanner in Python to understand:

- How basic socket connections work
- What “open” and “closed” ports mean
- Why unnecessary open ports increase attack surface

---

## What you will learn

By the end of this lab you will:

- Use Python’s `socket` module to connect to a target host and port
- Differentiate between open, closed, and unreachable ports
- Interpret basic scan output to think like an attacker and a defender

---

## Prerequisites

- Python 3.x installed
- Basic Python knowledge (functions, loops, exceptions)
- A terminal / shell
- A local environment you can safely scan (e.g. `127.0.0.1` / `localhost`)

> ⚠️ **Safety:** Only scan hosts you own or control.  
> In this lab, we recommend scanning **only** `localhost` or local lab VMs.

---

## Setup instructions

1. From the repo root:

   ```bash
   cd labs/lab-01-port-scanner
   ```

2. Inspect the starter script:

   ```bash
   cat port_scanner.py
   ```

3. (Optional) Run the script with `--help`:

   ```bash
   python port_scanner.py --help
   ```

---

## Exercise steps

1. **Understand the starter code**

   - Open `port_scanner.py` in your editor.
   - Identify:
     - How arguments are parsed (`--host`, `--port`, `--port-range`)
     - Where the socket connections happen
     - Where success vs failure is printed

2. **Scan a single port**

   - Run:

     ```bash
     python port_scanner.py --host 127.0.0.1 --port 22
     ```

   - Try different ports (e.g. 80, 443, 8080) and observe the results.
   - If you don’t have services on those ports, that’s fine—you will see them as closed.

3. **Scan a range of ports**

   - Run:

     ```bash
     python port_scanner.py --host 127.0.0.1 --port-range 1-1024
     ```

   - Note which ports appear open (if any).
   - Think about what services might be running there.

4. **Experiment with timeouts**

   - Use the `--timeout` argument to change how long the scanner waits for a connection:

     ```bash
     python port_scanner.py --host 127.0.0.1 --port 22 --timeout 0.2
     ```

   - Shorter timeouts make scans faster but less reliable on slow networks.

5. **Reflect**

   - What would an attacker learn from this output?
   - What should a defender learn from the same output?

---

## Questions

1. What is the difference between an **open** port and a **closed** port?
2. Why might a port appear “filtered” or unreachable even if something is listening?
3. How can you reduce your attack surface from a network perspective?
4. Which ports on your own machine are open, and do they all need to be?

---

## Remediation / best practices

- Only expose **necessary** services on network interfaces.
- Restrict access using:
  - Firewalls
  - Security groups
  - VPNs / bastions
- Regularly scan your own infrastructure to:
  - Detect unexpected open ports
  - Validate firewall and segmentation rules

Scanning from the attacker’s perspective helps you catch exposures before someone else does.

---

## Want the full pack?

This lab is one of **3 free previews** from a larger, structured lab pack.

If you found this useful and want:

- Many more labs (web, API, cloud, Linux, Python)
- Detailed walkthroughs and solutions
- A learning roadmap for students and junior engineers

> **👉 [Get the Full Hands-on Security Lab Pack →](https://hienntt93.github.io/hien-cybersecurity/learning/)**

Includes: 25 labs · walkthroughs · solutions · learning roadmap
