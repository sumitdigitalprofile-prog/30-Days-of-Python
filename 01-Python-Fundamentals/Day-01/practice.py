import copy

a = [[10, 20], [30, 40]]
b = copy.deepcopy(a)
b[0].append(50)
print(a)
print(b)
assert a == [[10, 20], [30, 40]]
assert b == [[10, 20, 50], [30, 40]]
