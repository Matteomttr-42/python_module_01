class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name.capitalize()
        self.height: float = round(height, 1)
        self.plantAge: int = age

    def __str__(self) -> str:
        return f"{self.name}: {self.height}cm, {self.plantAge} days old."

    def grow(self, growLevel: float) -> None:
        self.height = round(self.height + growLevel, 1)

    def age(self) -> None:
        self.plantAge += 1


def main() -> None:
    height: float = 25.0
    growMesure: float = 0.8
    rose = Plant("rose", height, 30)
    print("=== Garden Plant Growth ===")
    print(rose)
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow(growMesure)
        growMesure += growMesure
        rose.age()
        print(rose)
    print(f"Growth this week: {growMesure}cm")


if __name__ == "__main__":
    main()
