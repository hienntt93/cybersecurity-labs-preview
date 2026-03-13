from flask import Flask, render_template_string, request, redirect, url_for, session, abort

app = Flask(__name__)
# For a real app, use a long random secret and keep it out of source control.
app.secret_key = "preview-lab-only-change-me"

USERS = {
    1: {"id": 1, "username": "alice", "email": "alice@example.com", "notes": "Likes network security labs."},
    2: {"id": 2, "username": "bob", "email": "bob@example.com", "notes": "Interested in web app security."},
}

INDEX_TEMPLATE = """
<!doctype html>
<title>Lab 07 – IDOR Demo</title>
<h1>Lab 07 – IDOR Demo</h1>
<p>This is a small, intentionally vulnerable app for educational use only.</p>

{% if user %}
  <p>You are logged in as <strong>{{ user.username }}</strong>.</p>
  <p><a href="{{ url_for('profile', user_id=user.id) }}">View your profile</a></p>
  <p><a href="{{ url_for('logout') }}">Log out</a></p>
{% else %}
  <h2>Log in</h2>
  <form method="post" action="{{ url_for('login') }}">
    <label>Choose user:
      <select name="user_id">
        {% for u in users.values() %}
          <option value="{{ u.id }}">{{ u.username }}</option>
        {% endfor %}
      </select>
    </label>
    <button type="submit">Log in</button>
  </form>
{% endif %}

<hr>
<p>Lab instructions:</p>
<ol>
  <li>Log in as one user.</li>
  <li>Click "View your profile".</li>
  <li>Change the number in the URL (e.g. /profile/1 → /profile/2) and observe what happens.</li>
</ol>
"""

PROFILE_TEMPLATE = """
<!doctype html>
<title>Profile – {{ profile.username }}</title>
<h1>Profile: {{ profile.username }}</h1>

<ul>
  <li>ID: {{ profile.id }}</li>
  <li>Email: {{ profile.email }}</li>
  <li>Notes: {{ profile.notes }}</li>
</ul>

<p><a href="{{ url_for('index') }}">Back to home</a></p>
"""


def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return USERS.get(user_id)


@app.route("/", methods=["GET"])
def index():
    return render_template_string(INDEX_TEMPLATE, user=current_user(), users=USERS)


@app.route("/login", methods=["POST"])
def login():
    try:
        user_id = int(request.form.get("user_id", ""))
    except ValueError:
        return redirect(url_for("index"))

    if user_id not in USERS:
        return redirect(url_for("index"))

    session["user_id"] = user_id
    return redirect(url_for("index"))


@app.route("/logout", methods=["GET"])
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/profile/<int:user_id>", methods=["GET"])
def profile(user_id: int):
    """Intentionally vulnerable profile view (IDOR)."""
    profile_user = USERS.get(user_id)
    if not profile_user:
        abort(404)

    # No authorization check here → IDOR vulnerability.
    return render_template_string(PROFILE_TEMPLATE, profile=profile_user)


if __name__ == "__main__":
    # Debug mode is fine for this local lab. Do not run this in production.
    app.run(host="0.0.0.0", port=5000, debug=True)
