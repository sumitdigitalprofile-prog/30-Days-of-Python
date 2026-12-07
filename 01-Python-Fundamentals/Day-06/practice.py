class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def display(self):
        print('Account Holder:', self.name)
        print('Current Balance:', self.balance)


class Student:
    college = 'IMS Noida'

    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def check_result(self):
        if self.marks >= 40:
            return 'Pass'
        else:
            return 'Fail'

    def display(self):
        print('College:', Student.college)
        print('Name:', self.name)
        print('Roll No:', self.roll_no)
        print('Marks:', self.marks)
        print('Result:', self.check_result())
        print('-' * 30)


if __name__ == '__main__':
    account = BankAccount('Sumit', 5000)
    account.deposit(1000)
    account.display()
    s1 = Student('Sumit', 101, 85)
    s2 = Student('Rahul', 102, 32)
    s3 = Student('Aman', 103, 72)
    for student in (s1, s2, s3):
        student.display()
    s2.marks = 75
    print(s2.check_result())
    print(s1.marks)
