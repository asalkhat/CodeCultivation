class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def age(self) -> None:
        self._age += 1

    def grow(self) -> None:
        self._height = round(self._height + 2.1, 1)


# --------------------------------------------


class Flower(Plant):

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)

        self._color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color:  {self._color}")

        if self._bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")

    def bloom(self) -> None:
        self._bloomed = True


# --------------------------------------------


class Tree(Plant):

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)

        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter:  {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of", end=" ")
        print(f"{self._height}cm long and {self._trunk_diameter}cm wide.")


# --------------------------------------------


class Vegetable(Plant):

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
    ) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season:  {self._harvest_season}")
        print(f"Nutritional value:  {self._nutritional_value}")

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1

    def grow(self) -> None:
        super().grow()


# --------------------------------------------


if __name__ == "__main__":

    print("=== Garden Plant Types ===")

    rose = Flower("Rose", 15.0, 10, "red")
    oak = Tree("Oak", 200.0, 365, 5.0)
    tomato = Vegetable("Tomato", 5.0, 10, "April")

    print(f"=== {type(rose).__name__}")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print(f"\n=== {type(oak).__name__}")
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print(f"\n=== {type(tomato).__name__}")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()
