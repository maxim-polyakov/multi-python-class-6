def sum_list(numbers):
    # Базовый случай: если список пустой, возвращаем 0
    if not numbers:
        return 0
    # Рекурсивный случай: первый элемент + сумма оставшейся части списка
    return numbers[0] + sum_list(numbers[1:])

if __name__ == "__main__":
    print(sum_list([1, 2, 3, 4, 5]))  # Вывод: 15

    print(sum_list([-1, 1, -2, 3, -1, 3]))  # Вывод: 3