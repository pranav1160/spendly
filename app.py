import sqlite3

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from database.db import create_user, get_db, get_user_by_email, init_db, seed_db

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-me"

with app.app_context():
    init_db()
    seed_db()


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    confirm_password = request.form.get("confirm_password", "")

    error = None
    if not (name and email and password and confirm_password):
        error = "All fields are required."
    elif len(password) < 8:
        error = "Password must be at least 8 characters."
    elif password != confirm_password:
        error = "Passwords do not match."

    if error is None:
        try:
            create_user(name, email, password)
        except sqlite3.IntegrityError:
            error = "Email already registered."

    if error:
        flash(error, "error")
        return render_template("register.html", name=name, email=email)

    flash("Account created. Please sign in.", "success")
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("profile"))

    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    if not (email and password):
        flash("All fields are required.", "error")
        return render_template("login.html", email=email)

    user = get_user_by_email(email)
    if user is None or not check_password_hash(user["password_hash"], password):
        flash("Invalid email or password.", "error")
        return render_template("login.html", email=email)

    session.clear()
    session["user_id"] = user["id"]
    return redirect(url_for("profile"))


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been signed out.", "success")
    return redirect(url_for("login"))


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/profile")
def profile():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    # Hardcoded data for the Step 4 UI; Step 5 replaces this with DB queries.
    user = {
        "name": "Demo User",
        "email": "demo@spendly.com",
        "initials": "DU",
        "member_since": "January 2026",
    }
    transactions = [
        {"date": "23 Dec 2026", "description": "Dinner out", "category": "Food", "amount": 380.00},
        {"date": "19 Dec 2026", "description": "Miscellaneous", "category": "Other", "amount": 300.00},
        {"date": "15 Dec 2026", "description": "New shoes", "category": "Shopping", "amount": 2300.00},
        {"date": "11 Dec 2026", "description": "Movie night", "category": "Entertainment", "amount": 900.00},
        {"date": "08 Dec 2026", "description": "Pharmacy", "category": "Health", "amount": 650.00},
        {"date": "05 Dec 2026", "description": "Electricity bill", "category": "Bills", "amount": 1800.00},
        {"date": "04 Dec 2026", "description": "Metro card top-up", "category": "Transport", "amount": 120.00},
        {"date": "02 Dec 2026", "description": "Groceries", "category": "Food", "amount": 450.00},
    ]
    categories = [
        {"name": "Shopping", "total": 2300.00},
        {"name": "Bills", "total": 1800.00},
        {"name": "Entertainment", "total": 900.00},
        {"name": "Food", "total": 830.00},
        {"name": "Health", "total": 650.00},
        {"name": "Other", "total": 300.00},
        {"name": "Transport", "total": 120.00},
    ]
    stats = {
        "total_spent": sum(t["amount"] for t in transactions),
        "transaction_count": len(transactions),
        "top_category": categories[0]["name"],
    }
    return render_template(
        "profile.html",
        user=user,
        stats=stats,
        transactions=transactions,
        categories=categories,
        max_total=categories[0]["total"],
    )


@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return "Edit expense — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return "Delete expense — coming in Step 9"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
