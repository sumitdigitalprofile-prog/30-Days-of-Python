def calculate_total(*numbers):
    return sum(numbers)


def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


assert calculate_total(10, 20, 30) == 60
assert calculate_total(5, 10, 15, 20) == 50
assert calculate_total() == 0
assert add_item(100) == [100]
assert add_item(200) == [200]
