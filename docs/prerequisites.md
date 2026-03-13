# Prerequisites

Before running the labs in this repository, make sure you have the following:

---

## 1. Python

- **Version:** Python 3.8 or higher is recommended.
- **Check:**

  ```bash
  python --version
  # or
  python3 --version
  ```

- If you see a version starting with `3.`, you are good to go.

---

## 2. Git

- Used to clone the repository and pull updates.
- **Check:**

  ```bash
  git --version
  ```

If Git is not installed, see: https://git-scm.com/downloads

---

## 3. Terminal / shell

You should be comfortable running commands in:

- Terminal (macOS)
- cmd/PowerShell (Windows)
- Any Linux shell

Basic commands used in this repo:

- `cd` – change directory
- `ls` / `dir` – list files
- `python` / `python3` – run python scripts
- `docker` / `docker compose` – run containers (for Lab 07)

---

## 4. Docker & Docker Compose (Lab 07 only)

Lab 07 uses a small Flask app and Docker Compose to keep the environment consistent.

- **Check:**

  ```bash
  docker --version
  docker compose version
  ```

- Make sure Docker Desktop (or equivalent) is installed and running.

---

## 5. Editor

Use any text editor or IDE you are comfortable with, such as:

- VS Code
- PyCharm
- Vim / Neovim
- Sublime Text

You do not need a specific IDE; the labs are editor-agnostic.

---

Once these prerequisites are in place, proceed to:

- **`docs/installation.md`** for cloning and setup steps
- Individual lab `setup.md` files for lab-specific instructions
