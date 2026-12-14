"""Практическая работа №4. Работа с ветками в Git.

Консольная программа для работы с двумерным массивом (вариант 10).
Функции варианта: задания 7, 9, 26, 29, 31.
"""

from collections.abc import Callable
import textwrap
from typing import Any

import numpy as np
import numpy.typing as npt


IntArray = npt.NDArray[np.int64]
State = dict[str, Any]


# ===== Вспомогательные функции ввода =====


def read_int(
    prompt: str,
    min_value: int | None = None,
    max_value: int | None = None,
) -> int:
    """Запрашивает целое число, пока не будет введено корректное."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Ошибка: число должно быть не больше {max_value}.")
            continue
        return value


# ===== Пункт 1. Ввод размера массива =====


def input_size(state: State) -> None:
    """Пункт 1. Запрашивает размер массива (ширину и высоту)."""
    print("--- Ввод размера массива ---")
    cols = read_int("Элементов по ширине (столбцов): ", min_value=1)
    rows = read_int("Элементов по высоте (строк): ", min_value=1)
    state["rows"], state["cols"] = rows, cols
    state["array"] = None
    print(f"Размер задан: {rows} x {cols} (строк x столбцов).")


# ===== Пункт 2. Создание массива =====


def fill_manually(state: State) -> None:
    """Заполняет массив значениями, введёнными пользователем."""
    rows, cols = state["rows"], state["cols"]
    array: IntArray = np.zeros((rows, cols), dtype=np.int64)
    for i in range(rows):
        for j in range(cols):
            array[i, j] = read_int(f"Элемент [{i}][{j}]: ")
    state["array"] = array
    print("Массив создан вручную.")


def fill_randomly(state: State) -> None:
    """Заполняет массив случайными числами от 0 до 100."""
    shape = (state["rows"], state["cols"])
    state["array"] = np.random.randint(0, 101, size=shape, dtype=np.int64)
    print("Массив заполнен случайными целыми числами от 0 до 100.")


def create_array(state: State) -> None:
    """Пункт 2. Создание массива: вручную, автоматически или назад."""
    if state["rows"] == 0:
        print("Сначала задайте размер массива (пункт 1).")
        return
    while True:
        print()
        print("--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите вариант: ").strip()
        if choice == "1":
            fill_manually(state)
            return
        if choice == "2":
            fill_randomly(state)
            return
        if choice == "3":
            return
        print("Ошибка: введите число от 1 до 3.")


# ===== Пункт 3. Просмотр массива =====


def format_array(array: IntArray) -> str:
    """Возвращает массив в виде выровненного текста."""
    width = max(len(str(x)) for x in array.flat)
    return "\n".join(
        "  ".join(str(x).rjust(width) for x in row) for row in array
    )


def show_array(state: State) -> None:
    """Пункт 3. Выводит созданный массив на экран."""
    array: IntArray | None = state["array"]
    if array is None:
        print("Массив ещё не создан (пункт 2).")
        return
    rows, cols = array.shape
    print(f"Массив {rows} x {cols} (строк x столбцов):")
    print(format_array(array))


# ===== Пункт 4. Выполнение функций =====


def print_diagonals(array: IntArray) -> None:
    """Задание 7. Печатает главную и побочную диагонали массива."""
    rows, cols = array.shape
    if rows != cols:
        print("Примечание: матрица не квадратная, построены усечённые диагонали.")
    n = min(rows, cols)
    last = cols - 1
    main_diag = [array[i, i] for i in range(n)]
    anti_diag = [array[i, last - i] for i in range(n)]
    print("Главная диагональ: ", " ".join(map(str, main_diag)))
    print("Побочная диагональ:", " ".join(map(str, anti_diag)))


def sum_above_main_diagonal(array: IntArray) -> None:
    """Задание 9. Сумма элементов выше главной диагонали."""
    rows, cols = array.shape
    above = array[np.triu_indices(rows, k=1, m=cols)]
    if above.size == 0:
        print("Выше главной диагонали нет элементов, сумма равна 0.")
        return
    print("Элементы выше главной диагонали:", *above)
    print("Сумма:", above.sum())


def min_of_row_maxima(array: IntArray) -> None:
    """Задание 26. Минимум среди максимумов строк и его позиция."""
    row_max = array.max(axis=1)
    row = int(row_max.argmin())
    col = int(array[row].argmax())
    print("Максимумы строк:", *row_max)
    print("Минимальный из них:", row_max[row])
    print(f"Позиция элемента: строка {row}, столбец {col}")


def replace_by_first_row_sum(array: IntArray) -> None:
    """Задание 29. Замена элементов, меньших суммы первой строки."""
    first_sum = array[0].sum()
    result = array.copy()
    result[result < first_sum] = first_sum
    print("Сумма элементов первой строки:", first_sum)
    print("Результат замены:")
    print(format_array(result))
    print("(исходный массив не изменён)")


def sum_positive_in_rows_without_zero(array: IntArray) -> None:
    """Задание 31. Сумма положительных элементов в строках без нулей."""
    total: int = 0
    rows_used: list[int] = []
    for i, row in enumerate(array):
        if np.any(row == 0):
            continue
        total += int(row[row > 0].sum())
        rows_used.append(i)
    if rows_used:
        print("Строки без нулевых элементов:", *rows_used)
    else:
        print("Строк без нулевых элементов нет.")
    print("Сумма положительных элементов этих строк:", total)


def wait_back() -> None:
    """Показывает пункт «Назад» и ждёт, пока пользователь его выберет."""
    print()
    print("0. Назад")
    while input("Выберите пункт: ").strip() != "0":
        print("Ошибка: для возврата введите 0.")


FUNCTIONS: dict[str, tuple[str, Callable[[IntArray], None]]] = {
    "a": (
        "Напечатать главную и побочную диагонали двумерного массива "
        "(задание 7).",
        print_diagonals,
    ),
    "b": (
        "Вычислить сумму элементов массива, расположенных выше главной "
        "диагонали (задание 9).",
        sum_above_main_diagonal,
    ),
    "c": (
        "Найти минимальный элемент среди максимальных элементов строк "
        "и определить номер строки и столбца такого элемента "
        "(задание 26).",
        min_of_row_maxima,
    ),
    "d": (
        "Заменить все элементы, меньшие суммы элементов первой строки, "
        "на эту сумму (задание 29).",
        replace_by_first_row_sum,
    ),
    "e": (
        "Вычислить сумму положительных элементов, которые стоят в строках "
        "без нулевых элементов (задание 31).",
        sum_positive_in_rows_without_zero,
    ),
}


def run_functions(state: State) -> None:
    """Пункт 4. Меню функций варианта 10."""
    array: IntArray | None = state["array"]
    if array is None:
        print("Массив ещё не создан (пункт 2).")
        return
    while True:
        print()
        print("--- Выполнение функций ---")
        for key, (title, _) in FUNCTIONS.items():
            print(textwrap.fill(f"{key}) {title}", width=78,
                                subsequent_indent="   "))
        print("0. Назад")
        choice = input("Выберите функцию: ").strip().lower()
        if choice == "0":
            return
        if choice not in FUNCTIONS:
            print("Ошибка: введите букву от a до e или 0.")
            continue
        print()
        FUNCTIONS[choice][1](array)
        wait_back()


# ===== Главное меню и точка входа =====


def print_menu() -> None:
    """Выводит главное меню."""
    print()
    print("=== Главное меню ===")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр созданного массива")
    print("4. Выполнение функций")
    print("5. Выход")


def main() -> None:
    """Главный цикл программы."""
    state: State = {"rows": 0, "cols": 0, "array": None}
    while True:
        print_menu()
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            input_size(state)
        elif choice == "2":
            create_array(state)
        elif choice == "3":
            show_array(state)
        elif choice == "4":
            run_functions(state)
        elif choice == "5":
            print("Работа программы завершена.")
            break
        else:
            print("Ошибка: такого пункта меню нет. Введите число от 1 до 5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nРабота программы прервана пользователем.")
