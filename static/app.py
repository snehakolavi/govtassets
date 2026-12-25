import os
import secrets
from functools import wraps

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

ROLES = [
    {
        "name": "State Admin",
        "num": "01 / LEADERSHIP",
        "description": "Statewide overview, school assets and verification.",
    },
    {
        "name": "District Officer",
        "num": "02 / DISTRICT",
        "description": "Monitor schools, resources and district-level reports.",
    },
    {
        "name": "Headmaster",
        "num": "03 / SCHOOL",
        "description": "Manage school information, assets and maintenance.",
    },
    {
        "name": "Teacher",
        "num": "04 / CLASSROOM",
        "description": "View school assets and raise maintenance requests.",
    },
    {
        "name": "Maintenance Staff",
        "num": "05 / OPERATIONS",
        "description": "Access maintenance work and support school facilities.",
    },
]

ROLE_MAP = {r["name"]: r for r in ROLES}

# Demo accounts for local preview (replace with database-backed users in production).
DEMO_USERS = {
    "stateadmin": {
        "password_hash": generate_password_hash("admin123"),
        "role": "State Admin",
        "display_name": "State Administrator",
    },
    "district": {
        "password_hash": generate_password_hash("district123"),
        "role": "District Officer",
        "display_name": "District Education Officer",
    },
    "headmaster": {
        "password_hash": generate_password_hash("head123"),
        "role": "Headmaster",
        "display_name": "School Headmaster",
    },
    "teacher": {
        "password_hash": generate_password_hash("teacher123"),
        "role": "Teacher",
        "display_name": "Classroom Teacher",
    },
    "staff": {
        "password_hash": generate_password_hash("staff123"),
        "role": "Maintenance Staff",
        "display_name": "Maintenance Technician",
    },
}


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("index"))
        return view(*args, **kwargs)

    return wrapped


@app.route("/")
def index():
    return render_template(
        "index.html",
        roles=ROLES,
        selected_role=None,
        error=None,
    )


@app.route("/login", methods=["POST"])
def login():
    role = request.form.get("role", "").strip()
    username = request.form.get("username", "").strip().lower()
    password = request.form.get("password", "")

    if role not in ROLE_MAP:
        return (
            render_template(
                "index.html",
                roles=ROLES,
                selected_role=None,
                error="Please choose a role before signing in.",
            ),
            400,
        )

    user = DEMO_USERS.get(username)
    if (
        not user
        or user["role"] != role
        or not check_password_hash(user["password_hash"], password)
    ):
        return (
            render_template(
                "index.html",
                roles=ROLES,
                selected_role=role,
                error=f"Invalid credentials for {role}. Check README.md for demo logins.",
            ),
            401,
        )

    session["user"] = {
        "username": username,
        "role": user["role"],
        "display_name": user["display_name"],
    }
    flash(f"Signed in as {user['display_name']}.", "success")
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
@login_required
def dashboard():
    current_user = session["user"]
    role_info = ROLE_MAP.get(current_user["role"], {})
    return render_template(
        "dashboard.html",
        user=current_user,
        role_info=role_info,
    )


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    url = f"http://{host}:{port}"
    print("=" * 56)
    print("  School Asset Portal — Role Access")
    print(f"  Open URL: {url}")
    print("=" * 56)
    app.run(host=host, port=port, debug=False)
