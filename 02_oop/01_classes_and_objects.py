class Student:
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
# - __init__() initializes an object.
# - self refers to the current object.
# - self.name = name stores the name inside that object.
student1=Student("Swalih", 20, "CSE")
student1.display_info()
student2=Student("Rahul", 22, "ECE")
student2.display_info()