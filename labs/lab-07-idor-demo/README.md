# Lab 07 — IDOR Demo (Flask + Docker)

**Difficulty:** Beginner+  
**Estimated time:** 30–40 minutes  

---

## Objective

Run a small, intentionally vulnerable Flask application that exposes user profiles by numeric ID **without authorization**, then:

- Identify the IDOR vulnerability
- Exploit it locally by changing the URL
- Reason about a proper fix

---

## What you will learn

- What an **Insecure Direct Object Reference (IDOR)** is
- How missing access control checks expose other users’ data
- How session-based authentication and object IDs interact
- Why broken access control is one of the most critical web vulnerabilities

---

## Prerequisites

- Python 3.x
- Docker + Docker Compose (recommended)  
  or the ability to install Flask locally with `pip`
- Basic understanding of HTTP URLs and route parameters

> ⚠️ **Safety:** This lab is meant to be run **locally** only.  
> Do not deploy this vulnerable app to the public internet.

---

## Setup instructions

### Option A – Docker (recommended)

From the repo root:

```bash
cd labs/lab-07-idor-demo
docker compose up
```

Then open `http://127.0.0.1:5000` in your browser.

### Option B – Run Flask directly

```bash
cd labs/lab-07-idor-demo/app
pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:5000`.

---

## Exercise steps

1. **Start the app**

   - Use Docker or direct Flask.
   - Confirm you can see the homepage.

2. **Log in as a demo user**

   - Use the simple login form to choose a user (e.g., Alice or Bob).
   - Observe the landing page once logged in.

3. **Visit your profile**

   - Click the “View your profile” link.
   - Look at the URL in your browser:
     - It should look like `/profile/1` or `/profile/2`.

4. **Change the URL**

   - Manually change the ID in the URL to another number:
     - e.g. `/profile/1` → `/profile/2`
   - Press Enter.

5. **Observe the result**

   - If you can see **another user’s data** while logged in as yourself, you have found the IDOR vulnerability.
   - You have successfully accessed data for a user you are not logged in as.

6. **Inspect the code**

   - Open `app/app.py` in your editor.
   - Find the route for `/profile/<int:user_id>`.
   - Notice that it uses the `user_id` from the URL directly and does **not** check that it matches the logged-in user.

7. **Think about the fix**

   - Even if you don’t change the code, discuss:
     - How would you compare the requested `user_id` with the logged-in user?
     - What should happen if they do not match?

---

## Questions

1. What does IDOR stand for, and what does it mean in this lab?
2. How does the application currently decide which profile to show?
3. Why is trusting the `user_id` from the URL without authorization dangerous?
4. How could this vulnerability be exploited in a real SaaS application?

---

## Remediation / best practices

- Never trust only the ID from the URL or request body.
- Always enforce authorization at the application layer:
  - Check that the requested object (e.g., profile) **belongs to** the logged-in user (or that the user has the right role).
- Consider using:
  - Indirect references (e.g., opaque IDs)
  - Centralized authorization checks / middleware
- Log and monitor access to sensitive objects and admin endpoints.

In a real application, this would be a serious **broken access control** issue and could lead to data breaches.

---

## Want the full pack?

This lab is one of **3 free previews** from a larger, structured lab pack.

The full pack includes more:

- Web and API security labs (auth, access control, injection)
- Cloud and container scenarios
- Python automation for testing and tooling

> **👉 [Get the Full Hands-on Security Lab Pack →](https://hienntt93.github.io/hien-cybersecurity/learning/)**

Includes: 25 labs · walkthroughs · solutions · learning roadmap
