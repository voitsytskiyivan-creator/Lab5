data = input("Введіть числа квадрата через пробіл, рядки через кому: ")
rows = [list(map(int, row.split())) for row in data.split(',')]
n = len(rows)
if any(len(row) != n for row in rows):
    print(False)
else:
    magic_sum = sum(rows[0])
    is_magic = True
    for row in rows:
        if sum(row) != magic_sum:
            is_magic = False
            break
    if is_magic:
        for col in range(n):
            if sum(rows[row][col] for row in range(n)) != magic_sum:
                is_magic = False
                break
    if is_magic and sum(rows[i][i] for i in range(n)) != magic_sum:
        is_magic = False
    if is_magic and sum(rows[i][n-1-i] for i in range(n)) != magic_sum:
        is_magic = False
    print("Чи є магічним квадратом:", is_magic)