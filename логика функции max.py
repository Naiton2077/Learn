'''Jira TICKET-102: Поиск максимума в списке
Priority: High
Description:
Клиент жалуется, что встроенная функция max() в Python работает слишком быстро и непрозрачно. Бизнес требует написать свою реализацию.
Тебе нужно написать функцию find_max(numbers), которая принимает на вход список чисел (массив) и возвращает самое большое число из этого списка.

Acceptance Criteria:

Запрещено использовать встроенную функцию max(). Ты должен написать логику сам.

Внутри функции используй цикл for и условие if для сравнения чисел.

Если передан пустой список, функция должна вернуть None (или вывести сообщение, что список пуст).

Функция должна быть чистой (возвращать результат через return, а не просто делать print внутри себя). Вызывать print ты будешь снаружи функции.

'''
test_numbers = [15, 3, 99, 42, 7, 102, 5]
list_minus = [-10, -5, -2]
empty_list = []


def find_max(numbers:list[int]) -> int:
    if not numbers:
        return None
    max_number = numbers[0]
    for num in numbers:
        if max_number < num:
            max_number = num
    return max_number

print(find_max(test_numbers))
print(find_max(empty_list))
print(find_max(list_minus))
