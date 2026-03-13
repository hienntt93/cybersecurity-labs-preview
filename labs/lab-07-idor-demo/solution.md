# Lab 07 — IDOR Demo: Solution Overview

**What’s happening:**

- The app lets you log in as a demo user and stores your `user_id` in the session.
- The profile route uses the `user_id` from the URL to decide which profile to show.
- It never checks that the requested `user_id` matches the logged-in user’s ID.

**Why this is an IDOR:**

- You can directly reference other users’ data by changing the URL:
  - `/profile/1` → `/profile/2`
- The app does not enforce ownership or authorization, so you see another user’s data.

**How to fix it:**

- In the `/profile/<int:user_id>` route:
  - Fetch the current user from the session.
  - Compare `user_id` from the URL to `session["user_id"]`.
  - If they do not match, return a 403 or redirect.

Example pattern:

```python
@app.route("/profile/<int:user_id>")
def profile(user_id):
    user = current_user()
    if user is None:
        return redirect(url_for("index"))

    if user_id != user["id"]:
        abort(403)

    # now safe to show profile
```

This is not the only possible fix (role-based access control, ownership checks in a DB, etc.), but it illustrates the minimal change required to prevent IDOR in this small demo.

The key takeaway:

> **Never rely solely on the ID in the URL. Always enforce authorization on the server.**
