# Lab 07 — IDOR Demo: Setup

## Option A – Docker (recommended)

From the repo root:

```bash
cd labs/lab-07-idor-demo
docker compose up
```

Then visit:

- http://127.0.0.1:5000

To stop the lab:

```bash
docker compose down
```

## Option B – Run Flask directly (no Docker)

```bash
cd labs/lab-07-idor-demo/app
pip install -r requirements.txt
python app.py
```

Then open:

- http://127.0.0.1:5000

> Use this only on your local machine.  
> Do **not** expose this vulnerable app to the internet.
