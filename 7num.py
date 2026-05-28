numbers = [10, 20, 30, 40, 50]
search_number = int(input("Введите число для поиска: "))

for i in range(len(numbers)):
    if numbers[i] == search_number:
        print(f"Индекс числа: {i}")
        break
else:
    print("Нет такого числа")
