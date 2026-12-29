def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    return temp

def test_temperature() -> None:
    test = ['25', 'abc']
    for i in test:
        print(f"Input data is '{i}'")
        try :
            x = input_temperature(i)
            print(f"Temperature is now {x}°C")
            print()
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
            print()
    print("All tests completed - program didn't crash!")

if __name__ =="__main__":
    print("=== Garden Temperature ===")
    test_temperature()

