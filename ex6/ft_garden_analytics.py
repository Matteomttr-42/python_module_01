class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_count: int = 0
            self._age_count: int = 0
            self._show_count: int = 0

        def grow_update(self) -> None:
            self._grow_count += 1

        def age_update(self) -> None:
            self._age_count += 1

        def show_update(self) -> None:
            self._show_count += 1

        def set_grow_count(self, grow: int) -> None:
            if grow < 0:
                print("Grow update rejected")
            else:
                self._grow_count = grow

        def set_age_count(self, age: int) -> None:
            if age < 0:
                print("Age update rejected")
            else:
                self._age_count = age

        def get_grow_count(self) -> int:
            return self._grow_count

        def get_age_count(self) -> int:
            return self._age_count

        def get_show_count(self) -> int:
            return self._show_count

        def show_stats(self) -> None:
            print(f"Stats: {self._grow_count} grow, "
                  f"{self._age_count} age, "
                  f"{self._show_count} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name.capitalize()
        self._height: float = 0.0
        self._age: int = 0
        self._stats: Plant.Stats = self.Stats()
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

    @staticmethod
    def years_or_not(age: int) -> bool:
        return age > 365

    @classmethod
    def blank(cls) -> "Plant":
        return cls("unknown plant", 0.0, 0)

    def grow(self, grow_level: float) -> None:
        if grow_level < 0:
            print(f"{self._name}: Error, grow level can't be negative")
        else:
            self._height = round(self._height + grow_level, 1)
            self._stats.grow_update()

    def age(self) -> None:
        self._age += 1
        self._stats.age_update()

    def get_name(self) -> str:
        return self._name

    def get_stats(self) -> "Plant.Stats":
        return self._stats

    def show(self) -> None:
        self._stats.show_update()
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

    def bloom_grow(self, grow_level: float) -> None:
        print(f"[asking the {self._name.lower()} to grow and bloom]")
        self._bloom = True
        self.grow(grow_level)

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._bloom:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seeds: int = 0

    def one_time_update(self, grow_level: float, seeds_add: int) -> None:
        self.age()
        self.grow(grow_level)
        self._seeds += seeds_add

    def many_time_update(
        self, grow_level: float, seeds_add: int, days: int
    ) -> None:
        if days <= 0:
            print(f"{self._name}: Error, days can't be negative")
        elif seeds_add < 0:
            print(f"{self._name}: Error, seeds can't be negative")
        elif grow_level < 0:
            print(f"{self._name}: Error, grow can't be negative")
        else:
            print(f"[make {self._name.lower()} grow, age and bloom]")
            stats = self.get_stats()
            grow_count = stats.get_grow_count()
            age_count = stats.get_age_count()
            for _ in range(days):
                self.one_time_update(grow_level, seeds_add)
            self._bloom = True
            stats.set_grow_count(grow_count + 1)
            stats.set_age_count(age_count + 1)

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seeds}")


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade: int = 0

        def show_stats(self) -> None:
            super().show_stats()
            print(f" {self._shade} shade")

        def update_shade(self) -> None:
            self._shade += 1

    _stats: "Tree.Stats"

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = round(trunk_diameter, 1)

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(f"Tree {self._name} now produces a shade of {self._height}cm"
              f" long and {self._trunk_diameter}cm wide.")
        self._stats.update_shade()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.get_stats().show_stats()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.years_or_not(30)}")
    print(f"Is 400 days more than a year? -> {Plant.years_or_not(400)}")

    print("\n=== Flower")
    rose = Flower("rose", 15.0, 10, "red")
    rose.show()
    display_stats(rose)
    rose.bloom_grow(8.0)
    rose.show()
    display_stats(rose)

    print("\n=== Tree")
    oak = Tree("oak", 200.0, 365, 5.0)
    oak.show()
    display_stats(oak)
    oak.produce_shade()
    display_stats(oak)

    print("\n=== Seed")
    sunflower = Seed("sunflower", 80.0, 45, "yellow")
    sunflower.show()
    sunflower.many_time_update(1.5, 2, 20)
    sunflower.show()
    display_stats(sunflower)

    print("\n=== Anonymous")
    anonymous = Plant.blank()
    anonymous.show()
    display_stats(anonymous)


if __name__ == "__main__":
    main()
