import random


def init_array():
    """
    Инициализация массива случайными числами
    Возвращает список целых чисел
    """
    n = int(input("Введите размер массива N: "))
    # Генерируем массив случайных чисел от -100 до 100
    arr = [random.randint(-100, 100) for _ in range(n)]
    print(f"Массив из {n} элементов успешно создан!")
    return arr


def print_array(arr):
    """
    Вывод массива на экран
    """
    if not arr:
        print("Массив пуст!")
        return

    print("Текущий массив:")
    for i, value in enumerate(arr):
        print(f"arr[{i}] = {value}")


def edit_element(arr):
    """
    Редактирование i-го элемента массива
    """
    if not arr:
        print("Массив пуст! Нечего редактировать.")
        return

    try:
        i = int(input("Введите индекс элемента для редактирования: "))
        if i < 0 or i >= len(arr):
            print(f"Индекс должен быть в диапазоне [0, {len(arr) - 1}]")
            return

        new_value = int(input(f"Введите новое значение для arr[{i}]: "))
        old_value = arr[i]
        arr[i] = new_value
        print(f"Элемент arr[{i}] изменен: {old_value} -> {new_value}")
    except ValueError:
        print("Ошибка: введите целое число!")


def sum_negative_multiple_of_7(arr):
    """
    Вычисление суммы отрицательных элементов массива кратных 7
    """
    if not arr:
        print("Массив пуст!")
        return

    total = 0
    found = False

    for value in arr:
        # Проверяем: отрицательное И делится на 7 без остатка
        if value < 0 and value % 7 == 0:
            total += value
            found = True

    if found:
        print(f"Сумма отрицательных элементов кратных 7: {total}")
    else:
        print("Отрицательных элементов кратных 7 не найдено!")


def print_positive_even_elements(arr):
    """
    Вывод положительных четных элементов на экран
    """
    if not arr:
        print("Массив пуст!")
        return

    positive_even = []
    for value in arr:
        # Проверяем: положительное И четное
        if value > 0 and value % 2 == 0:
            positive_even.append(value)

    if positive_even:
        print("Положительные четные элементы:")
        for value in positive_even:
            print(value)
    else:
        print("Положительных четных элементов не найдено!")


def insertion_sort(arr):
    """
    Сортировка массива методом вставки
    """
    if not arr:
        print("Массив пуст!")
        return arr

    # Создаем копию массива для сортировки
    sorted_arr = arr.copy()

    # Реализация сортировки вставками
    for i in range(1, len(sorted_arr)):
        key = sorted_arr[i]
        j = i - 1

        # Сдвигаем элементы большие чем key
        while j >= 0 and sorted_arr[j] > key:
            sorted_arr[j + 1] = sorted_arr[j]
            j -= 1

        sorted_arr[j + 1] = key

    print("Массив отсортирован методом вставки!")
    return sorted_arr


def main():
    """
    Основная функция программы с меню
    """
    print("Программа для работы с одномерным массивом")
    print("=" * 50)

    # Инициализация массива перед циклом меню
    arr = init_array()

    # Бесконечный цикл меню
    while True:
        print("\n" + "=" * 50)
        print("МЕНЮ:")
        print("1. Вывести массив на экран")
        print("2. Редактировать i-й элемент массива")
        print("3. Вычислить сумму отрицательных элементов кратных 7")
        print("4. Вывести положительные четные элементы")
        print("5. Отсортировать массив методом вставки")
        print("6. Выход")
        print("=" * 50)

        choice = input("Выберите пункт меню (1-6): ")

        if choice == '1':
            print_array(arr)

        elif choice == '2':
            edit_element(arr)

        elif choice == '3':
            sum_negative_multiple_of_7(arr)

        elif choice == '4':
            print_positive_even_elements(arr)

        elif choice == '5':
            arr = insertion_sort(arr)
            print("Отсортированный массив:")
            print_array(arr)

        elif choice == '6':
            print("Выход из программы...")
            break

        else:
            print("Неверный выбор! Попробуйте снова.")


# Запуск программы
if __name__ == "__main__":
    main()
