import os
from functools import wraps

from flask import Flask, flash, redirect, render_template, session, url_for
from flask import request
from werkzeug.security import check_password_hash, generate_password_hash

from About import about_page


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "local-development-secret")
app.register_blueprint(about_page)

users = {}


def login_required(view):
	@wraps(view)
	def wrapped_view(*args, **kwargs):
		if "username" not in session:
			flash("Please log in to continue.", "info")
			return redirect(url_for("login"))
		return view(*args, **kwargs)

	return wrapped_view


@app.route("/")
def home():
	return render_template("home.html")


@app.route("/register", methods=["GET", "POST"])
def register():
	if request.method == "POST":
		username = request.form.get("username", "").strip()
		password = request.form.get("password", "")

		if not username or not password:
			flash("Enter both a username and password.", "error")
		elif username in users:
			flash("That username is already taken.", "error")
		else:
			users[username] = generate_password_hash(password)
			session["username"] = username
			flash("Account created successfully.", "success")
			return redirect(url_for("dashboard"))

	return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
	if request.method == "POST":
		username = request.form.get("username", "").strip()
		password = request.form.get("password", "")

		if username in users and check_password_hash(users[username], password):
			session["username"] = username
			flash("Welcome back!", "success")
			return redirect(url_for("dashboard"))

		flash("Incorrect username or password.", "error")

	return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
	return render_template("dashboard.html", username=session["username"])


@app.route("/logout")
def logout():
	session.pop("username", None)
	flash("You have been logged out.", "info")
	return redirect(url_for("home"))


if __name__ == "__main__":
	app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
