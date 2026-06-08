class Person:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name


class Employee(Person):
    def __init__(self, emp_id, name, dept, role, emp_type):
        super().__init__(emp_id, name)
        self.dept = dept
        self.role = role
        self.emp_type = emp_type


class SalariedEmployee(Employee):
    def __init__(self, emp_id, name, dept, role, salary):
        super().__init__(emp_id, name, dept, role, "Salaried")
        self.salary = salary

    def calculate_salary(self):
        da = 0.10 * self.salary
        hra = 0.15 * self.salary
        pf = 0.08 * self.salary
        return self.salary + da + hra - pf


class ContractEmployee(Employee):
    def __init__(self, emp_id, name, dept, role, hrs, rate):
        super().__init__(emp_id, name, dept, role, "Contract")
        self.hrs = hrs
        self.rate = rate

    def calculate_salary(self):
        return self.hrs * self.rate
