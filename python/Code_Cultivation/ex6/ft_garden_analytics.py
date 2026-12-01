class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def count_show_call(self) -> None:
            self._show_calls += 1

        def count_grow_call(self) -> None:
            self._grow_calls += 1

        def count_age_call(self) -> None:
            self._age_calls += 1

        def print_stats(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, {self._show_calls} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age_days = 0
        self._stats = Plant._Stats()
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
        self._stats.count_show_call()

    def grow(self) -> None:
        self._height = round(self._height + 0.8, 1)
        self._stats.count_grow_call()

    def age(self) -> None:
        self._age_days += 1
        self._stats.count_age_call()

    def show_stats(self) -> None:
        self._stats.print_stats()

    @staticmethod
    def is_older_than_year(days: int) -> None:
        if days > 365:
            print(f"Is {days} days more than a year? -> True")
        else:
            print(f"Is {days} days more than a year? -> False")

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, color: str, name: str,
                 height: float, age: int) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = False

    def bloom(self) -> None:
        self.is_blooming = True
        self._height = round(self._height + 7.2, 1)

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if not self.is_blooming:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def count_shade_call(self) -> None:
            self._shade_calls += 1

        def print_stats(self) -> None:
            super().print_stats()
            print(f"{self._shade_calls} shade")
    _stats: _TreeStats

    def __init__(self, trunk_diameter: float, name: str,
                 height: float, age: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._stats = Tree._TreeStats()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of "
              f"{self._height}cm long and {self.trunk_diameter}cm wide.")
        self._stats.count_shade_call()


class Vegetable(Plant):
    def __init__(self, harvest_season: str, name: str,
                 height: float, age: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def grow(self) -> None:
        super().grow()
        self._height = round(self._height + 1.3, 1)

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


class Seed(Flower):
    def __init__(self, color: str, name: str,
                 height: float, age: int) -> None:
        super().__init__(color, name, height, age)
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42

    def grow(self):
        super().grow()
        self._height = round(self._height + 22., 1)

    def age(self):
        super().age()
        self._age_days += 19

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.is_older_than_year(365)
    Plant.is_older_than_year(400)

    print()

    print("=== Flower")
    flower = Flower("red", "Rose", 15.0, 10)
    flower.show()
    display_stats(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow()
    flower.bloom()
    flower.show()
    display_stats(flower)

    print()

    print("=== Tree")
    tree = Tree(5.0, "Oak", 200.0, 365)
    tree.show()
    display_stats(tree)
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    display_stats(tree)

    print()

    print("=== Seed")
    seed = Seed("yellow", "Sunflower", 80.0, 45)
    seed.show()
    print(f"[make {seed.name} grow, age and bloom]")
    seed.grow()
    seed.age()
    seed.bloom()
    seed.show()
    display_stats(seed)
    print()

    print("=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    display_stats(unknown)
