class Plant:
    class Statistics:
        def __init__(self) -> None:
            self.__grow_calls = 0
            self.__age_calls = 0
            self.__show_calls = 0

        def increment_grow(self) -> None:
            self.__grow_calls += 1

        def increment_age(self) -> None:
            self.__age_calls += 1

        def increment_show(self) -> None:
            self.__show_calls += 1

        def display(self) -> None:
            print(f"Stats: {self.__grow_calls} grow,", end="")
            print(f"{self.__age_calls} age, {self.__show_calls} show")

    def __init__(self, name: str, Height: float, Age: int) -> None:
        self.name = name
        self._Height = 0.0
        self._Age = 0
        self.set_height(Height)
        self.set_age(Age)
        self.stats = self.Statistics()

    def show(self) -> None:
        self.stats.increment_show()
        print(f"{self.name}: ", end="")
        print(f"{self._Height}cm, ", end="")
        print(f"{self._Age} days old")

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._Height = height
            self._Height = round(self._Height, 1)

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._Age = age

    def get_height(self) -> float:
        return self._Height

    def get_age(self) -> int:
        return self._Age

    def age(self) -> None:
        self.set_age(self.get_age() + 1)
        self.stats.increment_age()

    def grow(self, height: float) -> None:
        self.set_height(self.get_height() + height)
        self.stats.increment_grow()

    @staticmethod
    def check(age: int) -> bool:
        return age > 365

    @classmethod
    def create(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, Height: float, Age: int, color: str) -> None:
        super().__init__(name, Height, Age)
        self.color = color
        self.bloome = False

    def bloom(self) -> None:
        self.bloome = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if (self.bloome == 1):
            print(f"{self.name}  is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        Height: float,
        Age: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, Height, Age)
        self.trunk_diameter = trunk_diameter
        self.produce = False
        self.shade_calls = 0

    def produce_shade(self) -> None:
        self.produce = True
        self.shade_calls += 1

    def display(self) -> None:
        self.stats.display()
        print(f"{self.shade_calls} shade")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")
        if (self.produce == 1):
            print(
                f"{self._Height}cm long and "
                f"{self.trunk_diameter}cm wide."
            )


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        Height: float,
        Age: int,
        harvest_season: str,
        nutritional_value: float
    ) -> None:
        super().__init__(name, Height, Age)
        self.nutritional_value = nutritional_value
        self.harvest_season = harvest_season

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

    def age(self) -> None:
        super().set_age(super().get_age() + 1)
        self.stats.increment_age()
        self.nutritional_value += 1

    def grow(self, hegit: float) -> None:
        super().set_height(super().get_height() + hegit)
        self.stats.increment_grow()
        self.nutritional_value += 1


class Seed(Flower):
    def __init__(
            self,
            name: str,
            Height: float,
            Age: int,
            color: str,
            seeds: int
    ):
        super().__init__(name, Height, Age, color)
        self.seeds = seeds

    def set_seeds(self, count: int) -> None:
        if self.bloome and count >= 0:
            self.seeds = count

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


def display_plant_statistics(plant: Plant) -> None:
    plant.stats.display()


if __name__ == "__main__":
    print("=== Garden Security System ===")
    print("=== Check year-old")
    print("Is 30 days more than a year -> ", Plant.check(30))
    print("Is 400 days more than a year -> ", Plant.check(400))

    print()
    print("Flower")
    f = Flower("Rose", 15.0, 10, "red")
    f.show()
    print(f"[statistics for {f.name}]")
    f.stats.display()
    print(f"[asking the {f.name} to grow and bloom]")
    f.bloom()
    f.grow(8.0)
    f.show()
    f.stats.display()
    print()
    print("Tree")
    t = Tree("Oak", 200.0, 365, 5.0)
    t.show()
    print(f"[statistics for {t.name}]")
    t.display()
    print(f"[asking the {t.name} to produce shade]")
    t.produce_shade()
    print(f"Tree {t.name} now produces a shade of 200.0cm ", end="")
    print(f"long and {t.trunk_diameter}cm wide.")
    t.display()
    print()
    print("seed")
    s = Seed("Sunflower", 80.0, 45, "yellow", 0)
    s.show()
    print(f"[make {s.name} grow, age and bloom]")
    s.bloom()
    s.grow(30.0)
    s.set_seeds(42)
    s.show()
    print(f"[statistics for {s.name}]")
    s.stats.display()

    print()
    print("Anonymous")
    x = Plant.create()
    x.show()
    print("[statistics for Unknown plant]")
    x.stats.display()
