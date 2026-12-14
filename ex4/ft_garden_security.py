class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name.capitalize()
        self._height: float = 0.0
        self._plantAge: int = 0
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
        else:
            self._height = round(height, 1)
        if (age < 0):
            print(f"{self._name}: Error, height can't be negative")
        else:
            self._plantAge = age

    def __str__(self) -> str:
        return f"{self._name}: {self._height}cm, {self._plantAge} days old."

    def grow(self, growLevel: float) -> None:
        self._height = round(self._height + growLevel, 1)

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
            print(f"Height updated: {height}cm")
            self._height = round(float(height), 1)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._plantAge


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("rose", 15.0, 10)
    print(f"Plant created: {rose}\n")
    rose.set_height(25)
    rose.set_age(30)
    rose.set_height(-10)
    rose.set_age(-20)
    print(f"\nGet height: {rose.get_height()}")
    print(f"Get age: {rose.get_age()}\n")
    print(f"Current state: {rose}")


if __name__ == "__main__":
    main()
