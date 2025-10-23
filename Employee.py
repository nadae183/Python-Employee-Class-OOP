class Employee:
    def __init__(self, emp_id, name, salary, department):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.department = department

    def calculate_salary(self, salary, hours_worked):
        overtime = 0
        if hours_worked > 50:
            overtime = hours_worked - 50
        self.salary = salary + (overtime * (salary / 50))

    def assign_department(self, new_department):
        self.department = new_department

    def print_employee_details(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)
# TEST
# Create 3 Employee objects
employee1 = Employee("ADAMS", "E7876", 50000, "ACCOUNTING")
employee2 = Employee("JONES", "E7499", 45000, "RESEARCH")
employee3 = Employee("MARTIN", "E7900", 50000, "SALES")
employee4 = Employee("SMITH", "E7698", 55000, "OPERATIONS")


#  Print global employee details
employee1.print_employee_details()
print("==========================================================")
employee2.print_employee_details()
print("==========================================================")
employee3.print_employee_details()
print("==========================================================")
employee4.print_employee_details()

# Assign department to employee 3 as OPERATIONS
employee3.assign_department("OPERATIONS")