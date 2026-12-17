class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self._age = age

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self._age += 1

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self._age} days old")


if __name__ == "__main__":
    starting_height = 25.0
    plant2 = Plant("Rose", starting_height, 30)
    print("=== Garden Plant Growth ===")
    print(f"{plant2.name}: {plant2.height}cm, {plant2.get_age()} days old")
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant2.grow()
        plant2.age()
        plant2.show()
    growth_total = round(plant2.height - starting_height, 1)
    print(f"Growth this week: {growth_total}cm")
