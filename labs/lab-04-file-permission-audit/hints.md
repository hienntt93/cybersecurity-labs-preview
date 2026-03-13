# Lab 04 — File Permission Audit: Hints

---

## Hint 1 – Reading `ls -l`

The output:

```text
-rw-r--r--  1 user group  1234 Jan  1 12:00 notes.txt
```

Breaks down as:

- `-` – regular file
- `rw-` – owner permissions
- `r--` – group permissions
- `r--` – other permissions

---

## Hint 2 – World-writable

Any file whose “other” section has a `w` is world-writable, for example:

- `rw-rw-rw-`
- `rwxrwxrwx`

---

## Hint 3 – Finding SUID/SGID

Use `find`:

```bash
find . -perm -4000 -o -perm -2000 -ls
```

- `-4000` → SUID
- `-2000` → SGID

---

## Hint 4 – Undoing risky permissions

- If you accidentally set `777`, revert to something like `755` or `644` depending on who needs what.
