n = int(input("Введите число n (n >= 1): "))
odd_numbers_list = [number for number in range(1, n + 1, 2)]
print(f"Список нечётных чисел от 1 до {n}:")
print(odd_numbers_list)
