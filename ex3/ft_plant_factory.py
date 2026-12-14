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
    print("=== Plant Factory Output ===")
    rose = Plant("rose", 25.0, 30)
    oak = Plant("oak", 200.0, 365)
    cactus = Plant("cactus", 5.0, 90)
    sunflower = Plant("sunflower", 80.0, 45)
    fern = Plant("fern", 15.0, 120)
    lst: list[Plant] = [rose, oak, cactus, sunflower, fern]
    for i in range(len(lst)):
        print(f"Created: {lst[i]}")


if __name__ == "__main__":
    main()
