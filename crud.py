from db import connect_db
from models import SalariedEmployee, ContractEmployee


# ---------------- ADD ----------------
def add_employee(data):
    conn = connect_db()
    cursor = conn.cursor()

    emp_type = data.get('type')

    if emp_type == "Salaried":
        salary = float(data.get('salary', 0))

        cursor.execute("""
            INSERT INTO employees (name, dept, role, salary, type)
            VALUES (?, ?, ?, ?, ?)
        """, (data['name'], data['dept'], data['role'], salary, emp_type))

    elif emp_type == "Contract":
        hrs = float(data.get('hrs', 0))
        rate = float(data.get('rate', 0))
        salary = hrs * rate

        cursor.execute("""
            INSERT INTO employees (name, dept, role, salary, type, hrs, rate)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (data['name'], data['dept'], data['role'], salary, emp_type, hrs, rate))

    conn.commit()
    conn.close()


# ---------------- VIEW ----------------
def view_employees():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()

    conn.close()
    return rows


# ---------------- UPDATE ----------------
def update_employee(emp_id, name, dept, role, salary, emp_type, hrs=None, rate=None):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE employees
        SET name=?, dept=?, role=?, salary=?, type=?, hrs=?, rate=?
        WHERE id=?
    """, (name, dept, role, salary, emp_type, hrs, rate, emp_id))

    conn.commit()
    conn.close()


# ---------------- DELETE ----------------
def delete_employee(emp_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM employees WHERE id=?", (emp_id,))
    conn.commit()
    conn.close()


# ---------------- SEARCH ----------------
def search_employee(emp_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees WHERE id=?", (emp_id,))
    row = cursor.fetchone()

    conn.close()
    return row