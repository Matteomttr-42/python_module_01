class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name.capitalize()
        self._height: float = 0.0
        self._plantAge: int = 0
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
        else:
            self._height = round(height)
        if (age < 0):
            print(f"{self._name}: Error, height can't be negative")
        else:
            self._plantAge = age

    def __str__(self) -> str:
        return f"{self._name}: {self._height}cm, {self._plantAge} days old."

    def grow(self, growLevel: float) -> None:
        self._height = round(self._height + growLevel)

    def age(self) -> None:
        self._plantAge += 1

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._plantAge = age
            print(f"Age updated: {self._plantAge} days")

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._plantAge


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._bloom: bool = False

    def show_color(self) -> None:
        print(f"Color: {self._color}")

    def show_bloom(self) -> None:
        if (not self._bloom):
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")

    def get_color(self) -> str:
        return self._color

    def get_bloom(self) -> bool:
        return self._bloom

    def set_color(self, color: str) -> None:
        self._color = color
        print(f"Color updated: {self._color} {self._name.lower()}")

    def set_bloom(self, bloom: bool) -> None:
        nameLower: str = self._name.lower()
        self._bloom = bloom
        if (self._bloom):
            print(f"Bloom updated: The {nameLower} is now in bloom")
        else:
            print(f"Bloom updated: The {nameLower} isn’t in bloom!")

    def bloom(self) -> None:
        if (not self._bloom):
            print(f"[asking the {self._name.lower()} to bloom]")
            self._bloom = True

    def show(self) -> None:
        print(self)
        self.show_color()
        self.show_bloom()


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = round(trunk_diameter)

    def show_diameter(self) -> None:
        print(f"Trunk diameter: {self._trunk_diameter}cm")

    def __str__(self) -> str:
        return f"{super().__str__()}\nTrunk diameter: {self._trunk_diameter}cm"

    def get_trunk_diameter(self) -> float:
        return self._trunk_diameter

    def set_trunk_diameter(self, diameter: float) -> None:
        if (diameter < 0):
            print(f"{self._name}: Error, trunk diameter can't be negative")
            print("Trunk diameter update rejected")
        else:
            self._trunk_diameter = diameter
            print(f"Trunk diameter updated: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(f"Tree Oak now produces a shade of {self._height}cm"
              f" long and {self._trunk_diameter}cm wide.")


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
        self._harvest_season: str = harvest_season
        self._nutritional_value: int = nutritional_value

    def time_update(self, grow_level: float) -> None:
        self.age()
        self.grow(grow_level)
        self._nutritional_value += 1

    def show_all(self) -> None:
        print(super().__str__())
        print("Harvest season: ")


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("rose", 15.0, 10, "red")
    rose.show()
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("oak", 200.0, 365, 5.0)
    print(oak)
    oak.produce_shade()

    print("=== Vegetable")


if __name__ == "__main__":
    main()
