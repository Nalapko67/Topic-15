class Building:
    def __init__(self, address: str, floors: int, area: float):
        self.address = address
        self.floors = floors
        self.area = area

    def info(self) -> str:
        return (
            f"Будинок | Адреса: {self.address} | "
            f"Поверхів: {self.floors} | Площа: {self.area:.1f} кв.м"
        )


class AcademicBuilding(Building):
    def __init__(self, address: str, floors: int, area: float, faculty: str, classrooms: int):
        super().__init__(address, floors, area)
        self.faculty = faculty
        self.classrooms = classrooms

    def info(self) -> str:
        return (
            f"Навчальний корпус | Адреса: {self.address} | "
            f"Поверхів: {self.floors} | Площа: {self.area:.1f} кв.м | "
            f"Факультет: {self.faculty} | Аудиторій: {self.classrooms}"
        )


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


def read_float(prompt: str, min_val: float = 0.0) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            val = float(raw)
            if val < min_val:
                print(f"Значення має бути не менше {min_val}.")
                continue
            return val
        except ValueError:
            print("Помилка: введіть число.")


if __name__ == "__main__":
    buildings: list[Building] = []
    count = read_int("Скільки об'єктів додати в масив? ", 1)

    for i in range(count):
        print(f"\nОб'єкт #{i + 1}: 1 - Будинок, 2 - Навчальний корпус")
        obj_type = read_int("Оберіть тип (1 або 2): ", 1)
        address = input("Адреса: ").strip()
        floors = read_int("Кількість поверхів: ", 1)
        area = read_float("Площа (кв.м): ", 1.0)

        if obj_type == 2:
            faculty = input("Факультет/напрям: ").strip()
            classrooms = read_int("Кількість аудиторій: ", 0)
            buildings.append(AcademicBuilding(address, floors, area, faculty, classrooms))
        else:
            buildings.append(Building(address, floors, area))

    print("\nРезультат:")
    for item in buildings:
        print(item.info())