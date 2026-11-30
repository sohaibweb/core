class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age_days = 0
        self.set_height(height)
        self.set_age(age)

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def set_age(self, age: int) -> bool:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        self._age_days = age
        return True

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_days

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age_days} days old")

    def grow(self) -> None:
        self._height = round(self._height + 0.8, 1)

    def age(self) -> None:
        self._age_days += 1


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10)
    print("Plant created:", end=' ')
    plant.show()
    print()

    height = 25.0
    age = 30
    if plant.set_height(height):
        print(f"Height updated: {height}cm")
    if plant.set_age(age):
        print(f"Age updated: {age} days")
    print()
    if plant.set_height(-25.0) is False:
        print("Height update rejected")
    if plant.set_age(-30) is False:
        print("Age update rejected")
    print()
    print("Current state:", end=' ')
    plant.show()
