# Lab 04 — File Permission Audit: Setup

## 1. Navigate to the lab

```bash
cd labs/lab-04-file-permission-audit
```

## 2. Create a test directory

```bash
mkdir -p demo
cd demo
```

## 3. Create demo files

```bash
touch notes.txt
mkdir logs
touch logs/app.log
touch secret.txt
```

## 4. Apply a variety of permissions

```bash
chmod 644 notes.txt
chmod 666 logs/app.log
chmod 600 secret.txt
```

(Optional) Fake SUID demo:

```bash
cp /bin/echo ./echo-root
chmod u+s ./echo-root
```

> Keep all these changes inside the `demo` directory to avoid impacting your real system.
