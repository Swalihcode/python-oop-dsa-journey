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
employee1 = Employee("Swalih", 25000)
employee2 = Employee("Rahul", 30000)
employee1.display_info()
employee2.display_info()

Employee.company = "Microsoft"
employee1.display_info()
employee2.display_info()