for i in range(10, 0, -1):
    print(i)

nums = [4, 8, 15, 16, 23, 42, 7, 7, 15]

def unique_desc(num):
    return sorted(set(num), reverse=True)

print(unique_desc(nums))

total = 0
for n in nums:
    if n % 2 ==0: # Определяет четность числа
        total += n # После чего добавляет в переменную

print(total)

def count_freq(numbers):
    freq = {}
    for n in numbers:
        freq[n] = freq.get(n, 0) +1
    return freq

print(count_freq(nums))

