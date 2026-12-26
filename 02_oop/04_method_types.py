class Employee:
    company = "Google"

    def __init__(self, name, salary):
        # Add instance attributes
        self.name = name
        self.salary = salary
        

    def display_info(self):
        # Display name, salary and company
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}") 
        print(f"Company: {self.company}\n")

    @classmethod
    def change_company(cls, new_company):
        # Change the company name
        cls.company = new_company

    @staticmethod
    def is_valid_salary(salary):
        # Check if salary is positive
        return salary > 0
# 1. display_info() — instance method that displays employee information.
# 2. change_company(new_company) — class method that updates the company name.
# 3. is_valid_salary(salary) — static method that returns True if salary is positive, otherwise False.

Employee1 = Employee("Swalih", 25000)
Employee1.display_info()

# After changing company:
Employee.change_company("Microsoft")
Employee1.display_info()
# output
# Employee: Swalih
# Salary: 25000
# Company: Google

# After changing company:
# Company: Microsoft

# Salary 25000 valid? True
# Salary -5000 valid? False