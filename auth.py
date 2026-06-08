from flask import request, redirect, render_template, session, flash

# simple user store (can upgrade later)
users = {"admin": "123"}


def login_user():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if users.get(username) == password:
            session["user"] = username   # ✅ store session
            return redirect("/dashboard")
        else:
            flash("Invalid Credentials")

    return render_template("login.html")