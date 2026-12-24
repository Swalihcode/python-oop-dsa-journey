class Employee:
    def __init__(self, name, salary=20000):
        # Initialize attributes
        self.name = name
        self.salary = salary

    def display_info(self):
        # Display employee details
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")

    def increase_salary(self, amount):
        # Increase salary
        if amount > 0:
            self.salary += amount
        else:
            print("Amount must be positive.")


employee1 = Employee("Swalih")
employee1.display_info()  # Output: Name: Swalih, Salary: 20000
employee1.increase_salary(5000)
employee1.display_info()  # Output: Name: Swalih, Salary: 25000