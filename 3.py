from typing import TypeVar

T = TypeVar("T", int, float)


def find_in_range(items: list[T], low: T, high: T) -> list[T]:
    if low > high:
        low, high = high, low
    return [x for x in items if low <= x <= high]


def read_int(prompt: str, min_val: int = 0) -> int:
    while True:
        try:
            val = int(input(prompt).strip())
            if val < min_val:
                print(f"Значення має бути не менше {min_val}.")
                continue
            return val
        except ValueError:
            print("Помилка: введіть ціле число.")


def read_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Помилка: введіть число.")


if __name__ == "__main__":
    values: list[float] = []
    count = read_int("Скільки чисел додати в масив? ", 1)

    for i in range(count):
        values.append(read_float(f"Елемент #{i + 1}: "))

    low_val = read_float("Нижня межа діапазону: ")
    high_val = read_float("Верхня межа діапазону: ")

    print("Динамічний масив:", values)
    print("Елементи в діапазоні:", find_in_range(values, low_val, high_val))