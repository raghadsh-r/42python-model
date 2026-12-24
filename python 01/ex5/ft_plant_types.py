class Plant:
    def __init__(self, name: str, Height: float, Age: int) -> None:
        self.name = name
        self._Height = 0.0
        self._Age = 0
        self.set_height(Height)
        self.set_age(Age)

    def show(self) -> None:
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

    def produce_shade(self) -> None:
        self.produce = True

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
        self.nutritional_value += 1

    def grow(self, hegit: float) -> None:
        super().set_height(super().get_height() + hegit)
        self.nutritional_value += 1


if __name__ == "__main__":
    print("=== Garden Security System ===")
    print("Flower")
    f = Flower("Rose", 15.0, 10, "red")
    f.show()
    print("[asking the rose to bloom]")
    f.bloom()
    f.show()
    print()
    print("Tree")
    t = Tree("Oak", 200.0, 365, 5.0)
    t.show()
    print("[asking the oak to produce shade]")
    t.produce_shade()
    t.show()
    print()
    print("Vegetable")
    v = Vegetable("Tomato", 5.0, 10, "April", 0)
    v.show()
    for i in range(1, 20, 1):
        v.age()
        v.grow(0.8)
    v.show()
