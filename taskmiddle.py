def is_palindrome(word):
    # Предварительная обработка строки: приводим к нижнему регистру и убираем пробелы
    processed_word = ''.join(word.lower().split())

    # Базовые случаи:
    # 1. Если строка пустая или состоит из одного символа - это палиндром
    if len(processed_word) <= 1:
        return True

    # 2. Если первый и последний символы не совпадают - не палиндром
    if processed_word[0] != processed_word[-1]:
        return False

    # Рекурсивный случай: проверяем внутреннюю часть строки
    return is_palindrome(processed_word[1:-1])

if __name__ == "__main__":
    print(is_palindrome('abc'))  # Вывод: False

    print(is_palindrome('abba'))  # Вывод: True

    print(is_palindrome('А роза упала на лапу Азора'))  # Вывод: True

    print(is_palindrome(''))  # Вывод: True (пустая строка)
    print(is_palindrome('a'))  # Вывод: True (один символ)
    print(is_palindrome('racecar'))  # Вывод: True
    print(is_palindrome('hello'))  # Вывод: False