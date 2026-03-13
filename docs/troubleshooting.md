# Troubleshooting

This page covers common issues when running the labs and how to fix them.

---

## Python not found

**Symptoms:**

- `python: command not found`
- `python is not recognized as an internal or external command`

**Fix:**

- Check `python3` as an alternative:

  ```bash
  python3 --version
  ```

- On Windows, ensure Python is added to your PATH during installation.
- On macOS/Linux, install Python via:
  - https://www.python.org/downloads/
  - Package manager (e.g., `brew install python` on macOS with Homebrew)

---

## Docker not running (Lab 07)

**Symptoms:**

- `Cannot connect to the Docker daemon`
- `docker: command not found`
- `docker compose: command not found`

**Fix:**

- Install Docker Desktop or Docker Engine for your OS:
  - https://docs.docker.com/get-docker/
- Start Docker Desktop / service.
- Verify:

  ```bash
  docker version
  docker compose version
  ```

---

## Port conflicts (Lab 07)

**Symptoms:**

- `Error starting userland proxy: listen tcp 0.0.0.0:5000: bind: address already in use`
- App refuses to start on port 5000.

**Fix:**

- Some other service is using port 5000.
- Options:
  - Stop the conflicting service (another Flask app, dev server, etc.).
  - Or change the port in `labs/lab-07-idor-demo/docker-compose.yml` and `app/app.py` (e.g. 5001).

---

## Permissions issues (Lab 04)

**Symptoms:**

- `Permission denied` when running the audit on system directories.
- Script prints messages about permission issues.

**Fix:**

- This is expected when you do not have permission to read certain system paths.
- For learning:
  - Start with a directory you fully control (e.g., a test folder in your home directory).
  - Only run audits on system directories if you understand the implications and have permissions.

---

## Virtual environment confusion

**Symptoms:**

- Packages seem “missing” even after installation.
- Different Python versions behave differently.

**Fix:**

- Check which Python you are using:

  ```bash
  which python
  # or
  where python
  ```

- If you created a `.venv`, make sure it is activated before installing dependencies or running labs.

---

If you are still stuck after trying these steps, carefully re-read the relevant lab’s `setup.md` and `README.md`. Many issues come from small typos or running commands in the wrong directory.

---
