marks = [35, 72, 28, 85, 40, 91, 19, 65]
passed = list(filter(lambda x: x >= 40, marks))
bonus = list(map(lambda x: x + 5, marks))
passed_bonus = [x + 5 for x in marks if x >= 40]
alternative = list(map(lambda x: x + 5, filter(lambda x: x >= 40, marks)))
assert passed_bonus == alternative
print("Passed:", passed)
print("Bonus:", bonus)
print("Passed with bonus:", passed_bonus)
