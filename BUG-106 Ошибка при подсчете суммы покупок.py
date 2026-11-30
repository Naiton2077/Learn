test_list = [127, 365, 888, 44.99, 55.6]
test_list2 = [-29, -33, -60]
empty_list = []

def calculate_total(prices:list[float | int]):
    if not prices:
        return 0
    total = 0
    for price in prices:
        total += price
    return total

print(calculate_total(test_list))
print(calculate_total(test_list2))
print(calculate_total(empty_list))