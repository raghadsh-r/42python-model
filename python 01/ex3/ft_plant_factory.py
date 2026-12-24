class Plant:
    def __init__(self, plant: str, Height: float, Age: int) -> None:
        self.plant = plant
        self.Height = Height
        self.Age = Age

    def show(self) -> None:
        print(f"{self.plant}: ", end="")
        print(f"{self.Height}cm, ", end="")
        print(f"{self.Age} days old")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")

    plant1 = Plant("Rose", 25.0, 30)
    plant2 = Plant("Oak", 200.0, 365)
    plant3 = Plant("Cactus", 5.0, 90)
    plant4 = Plant("Sunflower", 80.0, 45)
    plant5 = Plant("Fern", 15.0, 120)

    print("Created: ", end="")
    plant1.show()

    print("Created: ", end="")
    plant2.show()

    print("Created: ", end="")
    plant3.show()

    print("Created: ", end="")
    plant4.show()

    print("Created: ", end="")
    plant5.show()