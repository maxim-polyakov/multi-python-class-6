def find_value(tree, value):
    # Базовый случай: если текущий элемент - это искомое значение
    if tree == value:
        return True

    # Если текущий элемент - список, рекурсивно ищем в его элементах
    if isinstance(tree, list):
        # Проверяем каждый элемент списка
        for item in tree:
            # Если нашли значение в поддереве, возвращаем True
            if find_value(item, value):
                return True

    # Значение не найдено
    return False

if __name__ == "__main__":
    tree = [1, [2, [3, 4], 5], [6, 7]]
    value = 5
    print(find_value(tree, value))  # Вывод: True

    tree = [1, [2, [3, 4], 5], [6, 7]]
    value = 7
    print(find_value(tree, value))  # Вывод: True

    tree = [1, [2, [3, 4], 5], [6, 7]]
    value = 8
    print(find_value(tree, value))  # Вывод: False

    tree = [[1, 2], [[3, [4, 5]], 6], [7, [8, [9]]]]
    value = 4
    print(find_value(tree, value))  # Вывод: True
    value = 10
    print(find_value(tree, value))  # Вывод: False

    tree = ['a', [1, 'b', [True, None]], [3.14, ['hello']]]
    value = 'hello'
    print(find_value(tree, value))  # Вывод: True
    value = 'world'
    print(find_value(tree, value))  # Вывод: False