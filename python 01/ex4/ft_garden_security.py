class Plant:
    def __init__(self, name: str, Height: float, Age: int) -> None:
        self._name = name
        self._Height = 0.0
        self._Age = 0
        self.set_height(Height)
        self.set_age(Age)

    def show(self) -> None:
        print(f"{self._name}: ", end="")
        print(f"{self._Height}cm, ", end="")
        print(f"{self._Age} days old")

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._Height = height
            self._Height = round(self._Height, 1)

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._Age = age

    def get_height(self) -> float:
        return self._Height

    def get_age(self) -> int:
        return self._Age


if __name__ == "__main__":
    print("=== Garden Security System ===")

    plant = Plant("Rose", 15.0, 10)
    plant.show()
    plant.set_height(25.0)
    plant.set_age(30)
    plant.set_height(-5.0)
    plant.set_age(-1)
    print("Current state: ", end="")
    plant.show()
