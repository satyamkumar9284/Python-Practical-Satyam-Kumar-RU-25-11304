# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 3 | Question: 3.2
# Employee payroll using inheritance, overriding and polymorphism.

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aarav", "IT", 30000, 6000, 3000, 2000),
    PartTimeEmployee("E102", "Riya", "HR", 500, 40),
    Intern("E103", "Kabir", "AI", 12000, 0.90)
]

total = 0
print("MONTHLY PAYROLL REPORT")
print("-" * 65)
for employee in employees:
    salary = employee.calculate_salary()  # Polymorphic method call
    total += salary
    print(employee.display_info(), f"| Salary: Rs.{salary:,.2f}")
print("-" * 65)
print(f"Total monthly expenditure: Rs.{total:,.2f}")
