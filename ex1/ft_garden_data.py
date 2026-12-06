class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name: str = name
        self.height: int = height
        self.age: int = age

    def __str__(self) -> str:
        nameCapitalize: str = self.name.capitalize()
        return f"{nameCapitalize}: {self.height}cm, {self.age} days old."

    def show(self) -> None:
        nameCapitalize: str = self.name.capitalize()
        print(f"{nameCapitalize}: {self.height}cm, {self.age} days old")


def main() -> None:
    print("=== Garden Plant Registry ===")
    rose = Plant("rose", 25, 30)
    rose.show()
    sunflower = Plant("sunflower", 80, 45)
    sunflower.show()
    cactus = Plant("cactus", 15, 120)
    print(cactus)


if __name__ == "__main__":
    main()
