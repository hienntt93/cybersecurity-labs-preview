# Lab 07 — IDOR Demo: Hints

---

## Hint 1 – Session

Look for where the app stores the logged-in user:

- Search for `session["user_id"]` or similar.

---

## Hint 2 – Profile route

The vulnerable route will look something like:

```python
@app.route("/profile/<int:user_id>")
def profile(user_id):
    # ...
```

Ask yourself:

- Does this route check that `user_id` equals the current session’s user ID?

---

## Hint 3 – Fixing the bug

A minimal fix compares:

```python
if user_id != session.get("user_id"):
    abort(403)
```

Or redirects to the logged-in user’s own profile.

---

Use these hints only after you have tried to reason about the vulnerability yourself.
