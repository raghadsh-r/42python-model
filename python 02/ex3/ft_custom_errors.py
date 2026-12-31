class GardenError(Exception):
    def __init__(self, m="Unknown garden error"):
        super().__init__(m)

class PlantError(GardenError):
    def __init__(self, m="Unknown plant error"):
        super().__init__(m)

class WaterError(GardenError):
    def __init__(self, m="Unknown water error"):
        super().__init__(m)

def make_the_error(num):
    if(num == 0):
        raise PlantError("The tomato plant is wilting!")
    if num == 1:
        raise WaterError("Not enough water in the tank!")
    if num == 2:
        raise GardenError()
        
def catch_the_error():
    print("Testing PlantError...")
    try :
        make_the_error(0)
    except PlantError as e:
        print("Caught PlantError:",e)
    print()
    print("Testing WaterError...")
    try :
        make_the_error(1)
    except WaterError as e:
        print("Caught WaterError:",e)    
    print()
    print("Testing catching all garden errors...")
    try :
            make_the_error(0)
    except GardenError as e:
            print("Caught GardenError:",e) 
    try :
            make_the_error(1)
    except GardenError as e:
            print("Caught GardenError:",e) 
    
    print("\nAll custom error types work correctly!")

if __name__ =="__main__":
    print("=== Custom Garden Errors Demo ===")
    print()
    catch_the_error()