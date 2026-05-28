user_word = input("Введите слово для проверки: ").strip()
char_list = list(user_word)
reversed_char_list = char_list[::-1]
if char_list == reversed_char_list:
    print("Это палиндром")
else:
    print("Не палиндром")
