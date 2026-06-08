from flask import Flask, render_template, request, redirect, url_for, flash, session, Response
from db import create_table
from crud import *
from models import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

app = Flask(__name__)
app.secret_key = "secret123"

users = {"admin": "123"}


# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if users.get(username) == password:
            session["user"] = username   # ✅ SESSION START
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid Credentials")

    return render_template("login.html")


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)   # ✅ SESSION CLEAR
    return redirect(url_for("login"))


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:   # ✅ PROTECTION
        return redirect(url_for("login"))

    employees = view_employees()

    total = len(employees)
    avg_salary = sum([e[4] for e in employees]) / total if total else 0

    return render_template(
        "dashboard.html",
        employees=employees,
        total=total,
        avg_salary=avg_salary
    )


# ---------------- ADD EMPLOYEE ----------------
@app.route("/add", methods=["GET", "POST"])
def add_employee_page():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        try:
            data = request.form

            name = data["name"]
            dept = data["dept"]
            role = data["role"]
            emp_type = data["type"]

            # Validation
            if not name or not dept or not role:
                raise ValueError("All fields are required")

            if emp_type == "Salaried":
                salary = float(data.get("salary", 0))

                if salary < 0:
                    raise ValueError("Salary cannot be negative")

            elif emp_type == "Contract":
                hrs = float(data.get("hrs", 0))
                rate = float(data.get("rate", 0))

                if hrs < 0 or rate < 0:
                    raise ValueError("Hours/Rate cannot be negative")

            else:
                raise ValueError("Invalid Employee Type")

            # ✅ THIS IS THE MAIN FIX
            add_employee(data)

            flash("Employee Added Successfully")

        except ValueError as ve:
            flash(str(ve))

        except Exception as e:
            print(e)   # 👈 debug
            flash("Error adding employee")

        return redirect(url_for("dashboard"))

    return render_template("add_employee.html")

# ---------------- DELETE ----------------
@app.route("/delete/<int:emp_id>")
def delete(emp_id):
    if "user" not in session:
        return redirect(url_for("login"))

    delete_employee(emp_id)
    flash("Employee Deleted")
    return redirect(url_for("dashboard"))


# ---------------- UPDATE ----------------
@app.route("/update/<int:emp_id>", methods=["GET", "POST"])
def update(emp_id):
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        try:
            name = request.form["name"]
            dept = request.form["dept"]
            role = request.form["role"]
            emp_type = request.form["type"]

            if not name or not dept or not role:
                raise ValueError("All fields are required")

            if emp_type == "Salaried":
                salary = float(request.form["salary"])

                if salary < 0:
                    raise ValueError("Salary cannot be negative")

                update_employee(emp_id, name, dept, role, salary, emp_type)

            elif emp_type == "Contract":
                hrs = float(request.form["hrs"])
                rate = float(request.form["rate"])

                if hrs < 0 or rate < 0:
                    raise ValueError("Hours/Rate cannot be negative")

                salary = hrs * rate

                update_employee(emp_id, name, dept, role, salary, emp_type, hrs, rate)

            else:
                raise ValueError("Invalid Employee Type")

            flash("Employee Updated Successfully")

        except ValueError as ve:
            flash(str(ve))

        except Exception:
            flash("Error updating employee")

        return redirect(url_for("dashboard"))

    emp = search_employee(emp_id)
    return render_template("update.html", emp=emp)

# ---------------- SEARCH ----------------
@app.route("/search", methods=["POST"])
def search():
    if "user" not in session:
        return redirect(url_for("login"))

    keyword = request.form["keyword"]
    employees = view_employees()

    result = [
        e for e in employees
        if keyword.lower() in e[1].lower()
        or keyword.lower() in e[2].lower()
    ]

    return render_template(
        "dashboard.html",
        employees=result,
        total=len(result),
        avg_salary=0
    )


# ---------------- DOWNLOAD CSV ----------------
@app.route("/download")
def download_csv():
    if "user" not in session:
        return redirect(url_for("login"))

    employees = view_employees()

    def generate():
        yield "ID,Name,Department,Role,Salary,Type\n"
        for e in employees:
            yield f"{e[0]},{e[1]},{e[2]},{e[3]},{e[4]},{e[5]}\n"

    return Response(
        generate(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=employees.csv"}
    )


# ---------------- CHARTS ----------------
@app.route("/charts")
def charts():
    if "user" not in session:
        return redirect(url_for("login"))

    employees = view_employees()

    if not employees:
        return "No data available"

    dept_salary = {}
    dept_count = {}

    for e in employees:
        dept = e[2]
        salary = e[4]

        dept_salary[dept] = dept_salary.get(dept, 0) + salary
        dept_count[dept] = dept_count.get(dept, 0) + 1

    avg_salary = {k: dept_salary[k] / dept_count[k] for k in dept_salary}

    static_folder = os.path.join(app.root_path, "static")
    os.makedirs(static_folder, exist_ok=True)

    bar_path = os.path.join(static_folder, "bar.png")
    pie_path = os.path.join(static_folder, "pie.png")

    # BAR
    plt.figure()
    plt.bar(avg_salary.keys(), avg_salary.values())
    plt.title("Avg Salary by Dept")
    plt.savefig(bar_path)
    plt.close()

    # PIE
    plt.figure()
    plt.pie(dept_count.values(), labels=dept_count.keys(), autopct='%1.1f%%')
    plt.title("Employee Distribution")
    plt.savefig(pie_path)
    plt.close()

    return render_template("charts.html", bar="bar.png", pie="pie.png")


# ---------------- MAIN ----------------
if __name__ == "__main__":
    create_table()
    app.run(debug=True)