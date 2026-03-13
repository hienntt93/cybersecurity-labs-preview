# Lab 01 — Port Scanner: Setup

## 1. Navigate to the lab folder

From the repository root:

```bash
cd labs/lab-01-port-scanner
```

## 2. Verify Python

```bash
python --version
# or
python3 --version
```

You should see `Python 3.x`.

## 3. Run the starter script

```bash
python port_scanner.py --help
```

You should see usage information about `--host`, `--port`, and `--port-range`.

## 4. Recommended safe targets

- `127.0.0.1` / `localhost`
- Local VMs or containers you control

> ⚠️ **Do not** point the scanner at random internet hosts or networks without explicit permission.
