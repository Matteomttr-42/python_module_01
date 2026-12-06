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
            print(f"Height updated: {self._height} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._plantAge


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._bloom: bool = False


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = round(trunk_diameter)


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
        self.
