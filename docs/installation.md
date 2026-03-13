# Installation

This guide explains how to install and run the **Cybersecurity Labs Preview** locally.

---

## 1. Clone the repository

Open your terminal and run:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/cybersecurity-labs-preview.git
cd cybersecurity-labs-preview
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub handle if you forked the repo.

---

## 2. (Optional) Create a virtual environment for Python labs

For Labs 01 and 04, you can use your system Python or create a virtual environment:

```bash
python -m venv .venv
# or: python3 -m venv .venv

# Activate (macOS/Linux)
source .venv/bin/activate

# Activate (Windows, PowerShell)
.venv\Scripts\Activate.ps1
```

This step is optional but recommended to keep dependencies isolated.

---

## 3. Install dependencies for Lab 07 (Flask app)

Lab 07 uses Docker and Docker Compose. If you prefer to run Flask directly without Docker, you can:

```bash
cd labs/lab-07-idor-demo/app
pip install -r requirements.txt
python app.py
```

However, the **recommended** way for beginners is to use Docker Compose:

```bash
cd labs/lab-07-idor-demo
docker compose up
```

Then visit `http://127.0.0.1:5000` in your browser.

---

## 4. Running the labs

### Lab 01 — Port Scanner

```bash
cd labs/lab-01-port-scanner
python port_scanner.py --help
```

Then follow `README.md` in that folder.

### Lab 04 — File Permission Audit

```bash
cd labs/lab-04-file-permission-audit
python --version  # confirm Python
```

Follow the instructions in `README.md` and run the commands listed there in a **Linux shell** (or WSL on Windows).

### Lab 07 — IDOR Demo

```bash
cd labs/lab-07-idor-demo
docker compose up
```

Then open `http://127.0.0.1:5000` and follow the lab instructions.

---

## 5. Next steps

- If you encounter issues, see **`docs/troubleshooting.md`**.
- When you finish the preview labs and want more:

> **Full Hands-on Security Lab Pack →**  
> https://hienntt93.github.io/hien-cybersecurity/learning/
