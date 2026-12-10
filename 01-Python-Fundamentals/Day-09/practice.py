def squares():
    for i in range(1, 6):
        yield i * i

for num in squares():
    print(num)
