class Plant:
    def __init__(self, plant, Height, Age) -> None:
        self.plant = plant
        self.Height = Height
        self.Age = Age

    def show(self) -> None:
        print(f"{self.plant}: ", end="")
        print(f"{self.Height}cm, ", end="")
        print(f"{self.Age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant1 = Plant("Rose", 25, 30)
    plant1.show()
    plant2 = Plant("Sunflower", 80, 45)
    plant2.show()
    plant3 = Plant("Cactus", 15, 120)
    plant3.show()
