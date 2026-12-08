class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def calculate_salary(self):
        return self.get_salary()


class Manager(Employee):
    def calculate_salary(self):
        return super().calculate_salary() + 5000


e1 = Employee("Rahul", 30000)
m1 = Manager("Sumit", 40000)

for employee in [e1, m1]:
    print(employee.name, employee.calculate_salary())
