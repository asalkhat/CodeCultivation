class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}:  {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)

    def ages(self) -> None:
        self.age = self.age + 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant("Rose", 25.0, 30)
    initial = rose.height
    rose.show()
    rose.grow()
    rose.ages()

    for i in range(1, 8):
        if i == 7:
            print(f"=== Day {i} ===")
            rose.show()
            rose.ages()
        else:
            print(f"=== Day {i} ===")
            rose.show()
            rose.grow()
            rose.ages()

    print(f"Growth this week: {round(rose.height - initial, 1)}cm")
