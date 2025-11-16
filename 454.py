numbers = list(map(int, input("Введіть список чисел через пробіл: ").split()))
odd_numbers = []
for num in numbers:
    if num % 2 != 0:
        odd_numbers.append(num)
print("Непарні числа:", odd_numbers)