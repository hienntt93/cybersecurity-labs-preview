# Lab 04 — File Permission Audit (Linux)

**Difficulty:** Beginner  
**Estimated time:** 20–30 minutes  

---

## Objective

Learn how Linux file permissions work, how to spot risky permission settings (like world-writable files), and why they matter for security.

---

## What you will learn

- How to read and interpret Linux permission strings (e.g. `rwxr-xr-x`)
- How to use `chmod` to adjust permissions
- Why world-writable and SUID/SGID bits are dangerous if misused
- How file permissions can enable or block privilege escalation paths

---

## Prerequisites

- A Linux shell (native, VM, WSL, or container)
- Basic familiarity with:
  - `ls`
  - `cd`
  - `chmod`
- Python 3.x (for optional scripting / bonus tasks)

> ⚠️ **Safety:** Work in a test directory you control.  
> Do not change permissions on production or system-critical paths unless you know exactly what you’re doing.

---

## Setup instructions

1. From the repo root:

   ```bash
   cd labs/lab-04-file-permission-audit
   ```

2. Create a **demo directory** to experiment in:

   ```bash
   mkdir -p demo
   cd demo
   ```

3. Create some demo files and directories:

   ```bash
   touch notes.txt
   mkdir logs
   touch logs/app.log
   touch secret.txt
   ```

4. Set a mix of permissions:

   ```bash
   chmod 644 notes.txt          # typical file (rw-r--r--)
   chmod 666 logs/app.log       # world-writable log (rw-rw-rw-)
   chmod 600 secret.txt         # private file (rw-------)
   ```

5. (Optional) Create a fake SUID binary for demonstration only:

   ```bash
   cp /bin/echo ./echo-root
   chmod u+s ./echo-root        # set SUID bit on echo-root
   ```

> Do this only in your test directory. Do **not** randomly set SUID bits on real system binaries.

---

## Exercise steps

1. **List permissions**

   - In the `demo` directory, run:

     ```bash
     ls -l
     ```

   - Note the permission columns and how they differ between files.

2. **Identify world-writable files**

   - Look for `w` on the “other” part of the permission string (e.g. `rw-rw-rw-`).
   - Which files in your demo directory are world-writable?

3. **Find SUID/SGID files**

   - Run:

     ```bash
     find . -perm -4000 -o -perm -2000 -ls
     ```

   - This lists files with SUID (`-4000`) or SGID (`-2000`) bits set.

4. **Adjust risky permissions**

   - Change `logs/app.log` from `666` to something safer, like `640`:

     ```bash
     chmod 640 logs/app.log
     ls -l logs/app.log
     ```

   - Think about who really needs write access.

5. **(Optional) Write a small audit script**

   - Use Python and `os.walk` + `os.stat` to list files and print:
     - Path
     - Permission bits
     - Whether they are world-writable or have SUID/SGID set

---

## Questions

1. Why are world-writable files (`rw-rw-rw-`) considered risky?
2. What is the SUID bit, and how can it be abused if set incorrectly?
3. When would it be appropriate to use more restrictive permissions like `600` or `640`?
4. How could an attacker chain permission misconfigurations with other vulnerabilities?

---

## Remediation / best practices

- Avoid `chmod 777` and similar “allow everything” patterns.
- Use **least privilege**:
  - Grant only the permissions needed for normal operation.
- Regularly audit for:
  - World-writable files in sensitive directories
  - Unexpected SUID/SGID binaries (especially custom scripts)
- Document exceptions:
  - If a file **must** be world-writable or SUID/SGID for a good reason, document why.

---

## Want the full pack?

This lab is one of **3 free previews** from a larger, structured lab pack.

If you want more:

- Labs covering filesystem abuse, Linux hardening, and cloud permissions
- Walkthroughs and discussion of real-world misconfigurations
- A curated learning roadmap

> **👉 [Get the Full Hands-on Security Lab Pack →](https://hienntt93.github.io/hien-cybersecurity/learning/)**

Includes: 25 labs · walkthroughs · solutions · learning roadmap
