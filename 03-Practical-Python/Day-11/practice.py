import json

expense = {"food": 200, "travel": 100}

with open("expense.json", "w") as f:
    json.dump(expense, f)

with open("expense.json", "r") as f:
    data = json.load(f)

print(data)
