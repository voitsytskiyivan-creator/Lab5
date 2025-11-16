n = int(input("Введіть кількість рядків n: "))
lines = []
for i in range(n):
    lines.append(input(f"Введіть рядок №{i+1}: "))
max_len = max(len(s) for s in lines)
print("Номери найдовших рядків:")
for i in range(n):
    if len(lines[i]) == max_len:
        print(i + 1)