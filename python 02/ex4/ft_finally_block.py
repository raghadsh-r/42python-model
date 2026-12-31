class GardenError(Exception):
    def __init__(self, m="Unknown garden error"):
        super().__init__(m)

class PlantError(GardenError):
    def __init__(self, m="Unknown plant error"):
        super().__init__(m)

class WaterError(GardenError):
    def __init__(self, m="Unknown water error"):
        super().__init__(m)



def water_plant(plant_name) :
    if plant_name == plant_name.capitalize():
        print("[OK]")
    else:
        raise PlantError()


def for_test(lis):
        try:
            print("Opening watering system")
            for i in lis:
                print(f"Watering {i}:",end=' ')
                water_plant(i)
        except PlantError as e:
            print(f"Caught PlantError: Invalid plant name to water: '{i}'")
            print(".. ending tests and returning to main")
        finally:
            print("Closing watering system")
    

def test_watering_system():
    print("Testing valid plants...")
    for_test(["Tomato","Lettuce","Carrots"])
    print()
    print("Testing invalid plants...")
    for_test(["Tomato","lettuce","Carrots"])
    print()
    print("Cleanup always happens, even with errors!")


if __name__ =="__main__":
    print("=== Garden Watering System ===")
    print()
    test_watering_system()