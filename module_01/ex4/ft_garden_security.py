class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("height update rejected")
        else:
            self._height = height
            print(f"Height updated: {round(self._height, 1)}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}:  Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days")

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    pl = Plant("Rose", 15.0, 30)
    print("Created state: ", end="")
    print(f"{pl.name}: {pl.get_height()}cm, {pl.get_age()} days old")
    pl.set_height(25.0)
    pl.set_age(30)
    pl.set_height(-5.0)
    pl.set_age(-10)
    print("Current state: ", end="")
    pl.show()
