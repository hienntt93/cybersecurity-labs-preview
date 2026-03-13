# Getting Started

Welcome to the **Cybersecurity Labs Preview**.

This guide explains how to:

1. Understand the structure of the repository
2. Check that you have the right tools installed
3. Run your first lab

---

## 1. Repository layout

```text
cybersecurity-labs-preview/
  README.md           # Overview & CTAs
  docs/               # How-to guides (this folder)
  labs/               # The actual labs (01, 04, 07)
  resources/          # Learning path and reference links
  assets/             # Screenshots / diagrams (optional)
```

You will spend most of your time in `labs/`.

---

## 2. Recommended lab order

For most beginners, this order works well:

1. **Lab 01 — Port Scanner (Python)**  
   Learn basic sockets, port states, and why unnecessary open ports matter.

2. **Lab 04 — File Permission Audit (Linux)**  
   Understand permissions and how misconfigurations become security risks.

3. **Lab 07 — IDOR Demo (Flask + Docker)**  
   See how a simple access control mistake becomes a web vulnerability.

---

## 3. Check your prerequisites

Read **`docs/prerequisites.md`** for details. In short, you’ll need:

- **Python 3.x**
- **Git**
- **A terminal / shell**
- **Docker + Docker Compose** (for Lab 07 only)

---

## 4. Cloning the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/cybersecurity-labs-preview.git
cd cybersecurity-labs-preview
```

---

## 5. Running your first lab (example: Lab 01)

```bash
cd labs/lab-01-port-scanner
python port_scanner.py --help
```

Then follow **`labs/lab-01-port-scanner/README.md`**.

---

## 6. Safety reminder

All labs are designed for **local, educational use**:

- Scan **only** `localhost` or your own lab VMs.
- Do not point these tools at production or unknown systems.
- Treat this repository as a training ground, not a hacking toolkit.

---

If you enjoy the style and want many more labs, see:

> **Full Hands-on Security Lab Pack →**  
> https://hienntt93.github.io/hien-cybersecurity/learning/
