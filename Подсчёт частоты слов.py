
test_list1 = ["apple", "banana", "apple", "orange", "banana", "apple"]
empty_list = []

def count_words(words:list[str])-> dict[str, int]:
    result = {}
    for word in words:
        result[word] = result.get(word, 0) +1
    return  result

print(count_words(test_list1))
print(count_words(empty_list))