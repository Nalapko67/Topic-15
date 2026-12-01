from typing import Generic, TypeVar

A = TypeVar("A", int, float)
B = TypeVar("B", int, float)


class NumberPair(Generic[A, B]):
    def __init__(self, first: A, second: B):
        self.first: A = first
        self.second: B = second

    def sum_values(self) -> float:
        return float(self.first) + float(self.second)

    def as_tuple(self) -> tuple[A, B]:
        return (self.first, self.second)

    def __str__(self) -> str:
        return (
            f"Пара ({type(self.first).__name__}, {type(self.second).__name__}): "
            f"[{self.first}; {self.second}] | Сума: {self.sum_values():.2f}"
        )


def read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Помилка: введіть ціле число.")


def read_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Помилка: введіть дійсне число.")


if __name__ == "__main__":
    first_val = read_int("Введіть перше число (int): ")
    second_val = read_float("Введіть друге число (float): ")

    pair = NumberPair[int, float](first_val, second_val)
    print(pair)