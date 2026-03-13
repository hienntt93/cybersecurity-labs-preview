# Cybersecurity Labs Preview

> **Free, hands-on cybersecurity labs for motivated beginners.**  
> Evaluate the teaching style, lab structure, and difficulty before committing to the full Hands-on Security Lab Pack.

---

## What is this?

This is a **FREE preview repository** containing **3 self-contained labs** from a larger paid lab pack.

Each lab is designed to be:

- **Beginner-friendly** but technically accurate
- **Safe and local** (no internet targets, no external systems)
- **Practical and security-focused**, with clear objectives and explanations

You can clone this repo and start learning immediately—no signup, no email, no paywall.

---

## Labs included in this preview

All labs live under `labs/`:

1. **Lab 01 — Port Scanner (Python)**  
   Build a simple TCP port scanner, learn how ports work, and understand why exposed services matter for security.

2. **Lab 04 — File Permission Audit (Linux)**  
   Explore Linux file permissions, create demo files, and detect risky world-writable and misconfigured permissions.

3. **Lab 07 — IDOR Demo (Flask + Docker)**  
   Run a small web app with an Insecure Direct Object Reference (IDOR) bug, exploit it locally, and reason about proper access control.

Each lab directory contains:

- `README.md` – full lab instructions (objective, steps, questions, remediation, CTA)
- `objective.md` – focused learning objectives
- `setup.md` – environment and run instructions
- `hints.md` – progressive hints if you get stuck
- `solution.md` – explanation of a reference solution (no obfuscation)

---

## Who this preview is for

This repository is ideal for:

- **Students** studying cybersecurity, CS, or related fields
- **Junior engineers and interns** (dev, DevOps, SRE) exploring security
- **Career switchers** who want real labs instead of only theory
- Anyone who prefers **“learn by doing”** over purely theoretical content

Assumed background:

- Basic Python familiarity (variables, loops, functions)
- Comfortable using a **terminal** (cd, ls, python, docker)
- Curious and willing to read error messages and adjust

You do **not** need prior professional security experience.

---

## Safety notice (please read)

- These labs are designed to run on **your local machine or local containers only**.
- **Do not** scan or attack systems you do not own or have explicit written permission to test.
- Treat every exercise as **educational-use-only**.
- All examples are intentionally small and self-contained to keep you (and others) safe.

> ⚠️ **Educational Use Only**  
> Use these labs to learn concepts and techniques. Do not reuse code or techniques against unauthorized systems.

---

## Repository structure

```text
cybersecurity-labs-preview/
├── README.md
├── LICENSE
├── .gitignore
├── docs/
│   ├── getting-started.md
│   ├── prerequisites.md
│   ├── installation.md
│   └── troubleshooting.md
├── labs/
│   ├── lab-01-port-scanner/
│   ├── lab-04-file-permission-audit/
│   └── lab-07-idor-demo/
├── resources/
│   ├── learning-path.md
│   └── references.md
└── assets/
    └── screenshots/
```

High-level:

- `docs/` – how to get started, install, and troubleshoot
- `labs/` – the actual labs (each with its own mini-structure)
- `resources/` – suggested learning path and reference links
- `assets/` – space for screenshots or diagrams

---

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/cybersecurity-labs-preview.git
cd cybersecurity-labs-preview
```

### 2. Check prerequisites

See **`docs/prerequisites.md`** for details, but in short you’ll want:

- **Python 3.x**
- **Git**
- **A terminal / shell**
- **Docker + Docker Compose** (for Lab 07 only)

### 3. Run your first lab

**Example: Lab 01 – Port Scanner**

```bash
cd labs/lab-01-port-scanner
python port_scanner.py --help
```

Then follow the instructions in **`labs/lab-01-port-scanner/README.md`**.

**Example: Lab 07 – IDOR Demo**

```bash
cd labs/lab-07-idor-demo
docker compose up
```

Visit `http://127.0.0.1:5000` in your browser, then follow the lab README.

---

## Want the full pack?

This repo contains only **3 preview labs**.  
The full Hands-on Security Lab Pack includes:

- **25 labs** (web, API, cloud, Linux, and Python automation)
- Walkthroughs and solutions
- A structured **learning roadmap**
- Additional tooling and “next step” suggestions

👉 **Learn more and get the full pack:**  
**https://hienntt93.github.io/hien-cybersecurity/learning/**

---

## Educational-use-only note

This preview is **public** and intentionally accessible without any signup:

- You are free to use it in your own learning and personal portfolio.
- You may reference it in CVs or portfolios as “self-study labs.”

Please do **not**:

- Use these techniques against unauthorized targets
- Present these labs as your own proprietary material

---

## CTA – Next steps

1. Work through the three labs in order (01, 04, 07).
2. Reflect on:
   - Was the pacing right for you?
   - Did the explanations and hints help?
   - Did you understand **why** each concept matters for security?
3. If you like the format and want more:

> **👉 [Get the Full Hands-on Security Lab Pack →](https://hienntt93.github.io/hien-cybersecurity/learning/)**  
> 25 labs · detailed walkthroughs · solutions · learning roadmap for students and junior engineers.
