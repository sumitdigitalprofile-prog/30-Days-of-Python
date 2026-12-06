# Mini Expense Tracker
name = input("Enter expense name: ")
amount = input("Enter amount: ")

try:
    with open("expenses.txt", "a") as file:
        file.write(name + " - " + amount + "\n")

    print("\nAll Expenses:")
    with open("expenses.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("Error: File not found.")
