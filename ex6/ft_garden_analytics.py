#!/usr/bin/env python3


class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._stats: Plant.Statistics = self.Statistics()

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")
        self._stats._show_count += 1

    def age(self) -> None:
        self._age += 1
        self._stats._age_count += 1

    def grow(self) -> None:
        self._height = round(self._height + 2.1, 1)
        self._stats._grow_count += 1

    @staticmethod
    def check_age(day_old: int) -> bool:
        return day_old > 365

    @classmethod
    def anonymous(cls) -> Plant:
        return cls("Unknown plant", 0.0, 0)

    class Statistics:

        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def show_statistics(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, {self._show_count} show"
            )


class Flower(Plant):

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")

        if self._bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")

    def bloom(self) -> None:
        self._bloomed = True


class Tree(Plant):

    class Statistics(Plant.Statistics):

        def __init__(self) -> None:
            super().__init__()
            self._shade_count = 0

        def show_statistics(self) -> None:
            super().show_statistics()
            print(f"{self._shade_count} shade")

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        self._stats._shade_count += 1
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height}cm long and {self._trunk_diameter}cm wide."
        )


class Seed(Flower):

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        if self._bloomed:
            print(f"Seeds: {self._seeds}")


def display_statistics(plant: Plant) -> None:
    plant._stats.show_statistics()
