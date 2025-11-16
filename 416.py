numbers = list(map(int, input("Введіть список чисел через пробіл: ").split()))
unique_nums = []
for num in numbers:
    if numbers.count(num) == 1:
        unique_nums.append(num)
print("Числа, які зустрічаються лише один раз:", *unique_nums)