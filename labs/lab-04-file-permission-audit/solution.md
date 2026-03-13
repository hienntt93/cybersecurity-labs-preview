# Lab 04 — File Permission Audit: Solution Overview

This lab is more about **understanding** and **exploring** than a single script.

Key points:

- You created a small demo environment and set:
  - Normal file (`notes.txt`): `644`
  - World-writable log (`logs/app.log`): `666`
  - Private secret (`secret.txt`): `600`
- You used `ls -l` to read permissions and reason about who can do what.
- You optionally used `find` to detect SUID/SGID bits in your test directory.

If you wrote a Python script:

- It likely used `os.walk()` and `os.stat()` to iterate files.
- It printed file paths and permission bits (e.g. `0o0644`).
- It flagged:
  - World-writable files using bit masking on `st_mode`.
  - SUID/SGID using `stat.S_ISUID` / `stat.S_ISGID`.

The most important outcome is that you can now **look at a permissions string or octal value and tell if it’s risky**, and you know how to fix it using `chmod`.

Use the solution in `lab-01` as inspiration if you want to fully automate checks in your own environments.
