class DigitalDevice:
    def __init__(self, brand: str, model: str, price: float):
        self.brand = brand
        self.model = model
        self.price = price

    def info(self) -> str:
        return (
            f"Цифровий пристрій | Бренд: {self.brand} | "
            f"Модель: {self.model} | Ціна: {self.price:.2f} грн"
        )


class MobilePhone(DigitalDevice):
    def __init__(self, brand: str, model: str, price: float, os_name: str, sim_count: int):
        super().__init__(brand, model, price)
        self.os_name = os_name
        self.sim_count = sim_count

    def info(self) -> str:
        return (
            f"Мобільний телефон | Бренд: {self.brand} | "
            f"Модель: {self.model} | Ціна: {self.price:.2f} грн | "
            f"ОС: {self.os_name} | SIM: {self.sim_count}"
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
    devices: list[DigitalDevice] = []
    count = read_int("Скільки пристроїв додати в масив? ", 1)

    for i in range(count):
        print(f"\nПристрій #{i + 1}: 1 - Цифровий пристрій, 2 - Мобільний телефон")
        dev_type = read_int("Оберіть тип (1 або 2): ", 1)
        brand = input("Бренд: ").strip()
        model = input("Модель: ").strip()
        price = read_float("Ціна (грн): ", 0.0)

        if dev_type == 2:
            os_name = input("ОС (наприклад, Android або iOS): ").strip()
            sim_count = read_int("Кількість SIM: ", 1)
            devices.append(MobilePhone(brand, model, price, os_name, sim_count))
        else:
            devices.append(DigitalDevice(brand, model, price))

    print("\nРезультат:")
    for device in devices:
        print(device.info())