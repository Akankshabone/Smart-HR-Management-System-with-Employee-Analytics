from db import create_table
from models import *
from utils import *
from analytics import *
from crud import *
from auth import login
import asyncio

def menu():
    while True:
        print("\n--- HR SYSTEM ---")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Dashboard")
        print("7. Visualization")
        print("8. Async Fetch")
        print("9. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                emp_id = int(input("ID: "))
                name = validate_name(input("Name: "))
                dept = input("Dept: ")
                role = input("Role: ")
                salary = validate_salary(input("Salary: "))

                emp = SalariedEmployee(emp_id, name, dept, role, salary)
                add_employee(emp)

            elif choice == "2":
                for emp in view_employees():
                    print(emp)

            elif choice == "3":
                emp_id = int(input("Enter ID: "))
                name = input("Name: ")
                dept = input("Dept: ")
                role = input("Role: ")
                salary = float(input("Salary: "))

                update_employee(emp_id, name, dept, role, salary)

            elif choice == "4":
                emp_id = int(input("Enter ID: "))
                delete_employee(emp_id)

            elif choice == "5":
                emp_id = int(input("Enter ID: "))
                print(search_employee(emp_id))

            elif choice == "6":
                dashboard()

            elif choice == "7":
                visualize()

            elif choice == "8":
                asyncio.run(fetch_data_async())

            elif choice == "9":
                break

            else:
                print("Invalid choice")

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    create_table()
    if login():
        menu()
