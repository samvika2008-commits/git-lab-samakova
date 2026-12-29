n = int(input("Введите размер массива N: "))
a = [int(x) for x in input(f"Введите {n} элементов: ").split()]
locals_max = [a[i] for i in range(1, n - 1) if a[i] > a[i-1] and a[i] > a[i+1]]
if locals_max:
    last_max = locals_max[-1]
    min_of_maxs = min(locals_max)
    print("Последний локальный максимум:", last_max)
    print("Минимальный из локальных максимумов:", min_of_maxs)
else:
    print("Локальных максимумов нет.")