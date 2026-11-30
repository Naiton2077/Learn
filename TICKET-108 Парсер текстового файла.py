

# def count_word_in_file(filename, target_word: str):
#     try:
#         with open(filename, "r", encoding="utf=8") as file:
#             content = file.read().lower().split()
#         count = content.count(target_word)
#         return count
#     except FileNotFoundError:
#         return "Файл не найден"
#
# print(count_word_in_file("log.txt", "мир"))
# print(count_word_in_file("nofile.txt", "мир"))


import re

def count_word_in_file(filename, target_word: str):
    target_word = target_word.lower()  # Приводим искомое слово к нижнему регистру

    pattern = re.compile(r'\b' + re.escape(target_word) + r'\b')

    count = 0
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                count += len(pattern.findall(line.lower()))
        return count
    except FileNotFoundError:
        return "Файл не найден"

print(count_word_in_file("log.txt", "мир"))  # Выведет 2
print(count_word_in_file("nofile.txt", "мир"))  # Выведет Файл не найден