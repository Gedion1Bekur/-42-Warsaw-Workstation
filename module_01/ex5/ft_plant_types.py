#!/usr/bin/env Python3

class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        growth_rate: float = 0.8
    ) -> None:
        self.name = name
        self.height = height
        self._age = age
        self.growth_rate = growth_rate

    def age(self, days: int = 1) -> None:
        self._age += days

    def grow(self) -> None:
        self.height += self.growth_rate

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self._age} days old")


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str
    ) -> None:
        super().__init__(name, height, age, 0.0)
        self.color = color
        self.is_bloomed = False

    def bloom(self) -> None:
        self.is_bloomed = True
        self.show()

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")

        if not self.is_bloomed:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age, 0.0)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
                    f"Tree {self.name} now produces a shade of "
                    f"{self.height}cm long and {self.trunk_diameter}cm wide."
                )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str
    ) -> None:
        super().__init__(name, height, age, 2.0)
        self.nutritional_value = 0
        self.harvest_season = harvest_season

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.height += float(days) * 2
        self.nutritional_value += days

    def grow(self) -> None:
        super().grow()

    def show(self) -> None:
        super().show()
        print(
            f"Harvest season: {self.harvest_season}\n"
            f"Nutritional value: {self.nutritional_value}"
            )


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print(f"[asking the {rose.name} to bloom]")
    rose.bloom()
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print(f"[asking the {oak.name} to produce shade]")
    oak.produce_shade()
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    tomato.age(20)
    tomato.grow()
    tomato.show()
