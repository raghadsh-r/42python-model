class Plant:
    def __init__(self, plant: str, Height: float, Age: int) -> None:
        self.plant = plant
        self.Height = Height
        self.Age = Age
        self.show()

    def show(self) -> None:
        print(f"{self.plant}: ", end="")
        print(f"{self.Height}cm, ", end="")
        print(f"{self.Age} days old")

    def age(self) -> None:
        self.Age += 1

    def grow(self, Height: float) -> None:
        self.age()
        self.Height += Height
        self.Height = round(self.Height, 1)
        self.show()


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    plant1 = Plant("Rose", 25.0, 30)
    groth: float = 0
    for i in range(1, 8, 1):
        print(f"=== Day {i} ===")
        plant1.grow(0.8)
        groth += 0.8
    print(f"Growth this week: {round(groth, 1)}cm")
