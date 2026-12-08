class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name.capitalize()
        self._height: float = 0.0
        self._age: int = 0
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
        else:
            self._height = round(height, 1)
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
        else:
            self._age = age

    def __str__(self) -> str:
        return f"{self._name}: {self._height}cm, {self._age} days old"

    def grow(self, grow_level: float) -> None:
        if grow_level < 0:
            print(f"{self._name}: Error, grow level can't be negative")
        else:
            self._height = round(self._height + grow_level, 1)

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(self)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._bloom: bool = False

    def bloom(self) -> None:
        if not self._bloom:
            print(f"[asking the {self._name.lower()} to bloom]")
            self._bloom = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._bloom:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = round(trunk_diameter, 1)

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(f"Tree {self._name} now produces a shade of {self._height}cm"
              f" long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: int
    ) -> None:
        super().__init__(name, height, age)
        self._harvest_season: str = harvest_season.capitalize()
        self._nutritional_value: int = nutritional_value

    def one_time_update(self, grow_level: float) -> None:
        self.age()
        self.grow(grow_level)
        self._nutritional_value += 1

    def many_time_update(self, grow_level: float, days: int) -> None:
        if days <= 0:
            print(f"{self._name}: Error, days can't be negative")
        elif grow_level < 0:
            print(f"{self._name}: Error, grow level can't be negative")
        else:
            print(f"[make {self._name.lower()} grow and age "
                  f"for {days} days]")
            for _ in range(days):
                self.one_time_update(grow_level)

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("rose", 15.0, 10, "red")
    rose.show()
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("oak", 200.0, 365, 5.0)
    oak.show()
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("tomato", 5.0, 10, "april", 0)
    tomato.show()
    tomato.many_time_update(2.1, 20)
    tomato.show()


if __name__ == "__main__":
    main()
