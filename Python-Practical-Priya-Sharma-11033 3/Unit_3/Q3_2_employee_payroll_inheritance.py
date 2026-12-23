# Name: Priya Sharma
# Roll Number: 11033
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<8} {self.name:<15} {self.department:<12} "
              f"Rs. {self.calculate_salary():,.2f}")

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

employees = []
count = int(input("How many employees? "))

for _ in range(count):
    print("\n1.Full-time 2.Part-time 3.Intern")
    kind = input("Employee type: ")
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    department = input("Department: ")

    if kind == "1":
        base = float(input("Base salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))
        employees.append(FullTimeEmployee(emp_id, name, department, base,
                                          hra, da, bonus))
    elif kind == "2":
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))
        employees.append(PartTimeEmployee(emp_id, name, department, rate, hours))
    elif kind == "3":
        stipend = float(input("Fixed stipend: "))
        attendance = float(input("Attendance factor (0 to 1): "))
        employees.append(Intern(emp_id, name, department, stipend, attendance))
    else:
        print("Invalid type; employee skipped.")

print("\n--- MONTHLY PAYROLL REPORT ---")
print(f"{'ID':<8} {'Name':<15} {'Department':<12} Salary")
total = 0
for employee in employees:
    employee.display_info()
    total += employee.calculate_salary()
print(f"\nTotal monthly expenditure: Rs. {total:,.2f}")
