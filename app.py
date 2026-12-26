import csv
import io
import os
import sqlite3
from functools import wraps
from flask import Flask, Response, g, render_template, request, redirect, url_for, session, flash, abort
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY", "campus-complaint-dev-key"),
    DATABASE="complaints.db",
)
CATEGORIES = ["Classroom", "Laboratory", "Furniture", "Electricity", "Internet"]
STATUSES = ["Pending", "In Progress", "Resolved"]


def db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON;")
    return g.db


@app.teardown_appcontext
def close_db(error):
    if "db" in g:
        g.pop("db").close()


def init_db():
    with app.app_context():
        db().executescript("""
        CREATE TABLE IF NOT EXISTS users(
          id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL,
          password TEXT NOT NULL, role TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS complaints(
          id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id),
          category TEXT NOT NULL, location TEXT NOT NULL, description TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'Pending',
          created TEXT DEFAULT (datetime('now','localtime')));
        """)
        db().execute(
            "INSERT OR IGNORE INTO users(username,password,role) VALUES(?,?,?)",
            ("admin", generate_password_hash("admin123"), "admin"),
        )
        db().commit()


def login_required(role):
    def wrap(view):
        @wraps(view)
        def inner(*args, **kwargs):
            if "user_id" not in session:
                return redirect(url_for("login"))
            if session.get("role") != role:
                abort(403)
            return view(*args, **kwargs)
        return inner
    return wrap


def _redirect_dashboard():
    return redirect(url_for("admin" if session.get("role") == "admin" else "student"))


# Module 1: Accounts
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "GET" and "user_id" in session:
        return _redirect_dashboard()
    selected_role = request.values.get("role", "")
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = db().execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
        if user and check_password_hash(user["password"], password):
            if selected_role in ("student", "admin") and user["role"] != selected_role:
                flash(f"This account is not registered as {selected_role}.")
                return render_template("auth.html", register=False, role=selected_role)
            session.clear()
            session.update(user_id=user["id"], role=user["role"], name=user["username"])
            return _redirect_dashboard()
        flash("Wrong username or password.")
        return render_template("auth.html", register=False, role=selected_role or "student")
    if selected_role not in ("student", "admin"):
        return render_template("role_select.html")
    return render_template("auth.html", register=False, role=selected_role)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET" and "user_id" in session:
        return _redirect_dashboard()
    if request.method == "POST":
        name = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if len(name) < 3 or len(password) < 6:
            flash("Username needs 3+ characters and password 6+.")
        else:
            try:
                db().execute(
                    "INSERT INTO users(username,password,role) VALUES(?,?,'student')",
                    (name, generate_password_hash(password)),
                )
                db().commit()
                flash("Account created. You can log in now.")
                return redirect(url_for("login", role="student"))
            except sqlite3.IntegrityError:
                flash("That username is already taken.")
    return render_template("auth.html", register=True, role="student")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# Module 2: Student complaints
@app.route("/student", methods=["GET", "POST"])
@login_required("student")
def student():
    if request.method == "POST":
        category = request.form.get("category", "")
        location = request.form.get("location", "").strip()
        description = request.form.get("description", "").strip()
        if category not in CATEGORIES or not location or not description:
            flash("Please fill in every field.")
        elif len(location) > 120 or len(description) > 1000:
            flash("Location (max 120 chars) or description (max 1000 chars) is too long.")
        else:
            db().execute(
                "INSERT INTO complaints(user_id,category,location,description) VALUES(?,?,?,?)",
                (session["user_id"], category, location, description),
            )
            db().commit()
            flash("Complaint submitted.")
            return redirect(url_for("student"))
    rows = db().execute(
        "SELECT * FROM complaints WHERE user_id=? ORDER BY id DESC",
        (session["user_id"],),
    ).fetchall()
    return render_template("student.html", rows=rows, categories=CATEGORIES)


# Module 3: Admin management and summary
def _filtered_complaints(status_filter, category_filter):
    query = """SELECT c.*, u.username FROM complaints c
               JOIN users u ON u.id=c.user_id WHERE 1=1"""
    params = []
    if status_filter in STATUSES:
        query += " AND c.status=?"
        params.append(status_filter)
    if category_filter in CATEGORIES:
        query += " AND c.category=?"
        params.append(category_filter)
    query += " ORDER BY c.id DESC"
    return db().execute(query, params).fetchall()


@app.route("/admin")
@login_required("admin")
def admin():
    all_rows = db().execute("SELECT status, category FROM complaints").fetchall()
    by_status = {s: sum(r["status"] == s for r in all_rows) for s in STATUSES}
    by_category = {c: sum(r["category"] == c for r in all_rows) for c in CATEGORIES}
    total_count = len(all_rows)
    resolution_rate = round((by_status["Resolved"] / total_count) * 100, 1) if total_count else 0.0

    status_filter = request.args.get("status", "")
    category_filter = request.args.get("category", "")
    rows = _filtered_complaints(status_filter, category_filter)

    return render_template(
        "admin.html",
        rows=rows,
        statuses=STATUSES,
        categories=CATEGORIES,
        by_status=by_status,
        by_category=by_category,
        total_count=total_count,
        resolution_rate=resolution_rate,
        status_filter=status_filter,
        category_filter=category_filter,
    )


@app.route("/admin/update/<int:cid>", methods=["POST"])
@login_required("admin")
def update(cid):
    status = request.form.get("status", "")
    if status not in STATUSES:
        abort(400)
    cur = db().execute("UPDATE complaints SET status=? WHERE id=?", (status, cid))
    db().commit()
    if cur.rowcount == 0:
        abort(404)
    flash(f"Complaint #{cid} updated.")
    return redirect(url_for("admin"))


@app.route("/admin/export")
@login_required("admin")
def export_csv():
    status_filter = request.args.get("status", "")
    category_filter = request.args.get("category", "")
    rows = _filtered_complaints(status_filter, category_filter)

    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["ID", "Student", "Category", "Location", "Description", "Status", "Created"])
    for r in rows:
        writer.writerow([r["id"], r["username"], r["category"], r["location"], r["description"], r["status"], r["created"]])

    return Response(
        buf.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=complaints_summary.csv"},
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
