nums = [1, 2, 3, 4, 5, 6]
odd_list = [1, 3, 5]
empty_list = []

def get_even_numbers(numbers:list[int]) -> list[int]:
    even_numbers = []
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
    return  even_numbers

print(get_even_numbers(nums))
print(get_even_numbers(odd_list))
print(get_even_numbers(empty_list))