def garden_operations(operation_number):
    if operation_number == 0:
        try:
            int("abc")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
    elif operation_number == 1:
        try:
            x = 10/0
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
    elif operation_number == 2:
        try:
            x = open("raghad.txt","r")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
    elif operation_number == 3:
        try:
            x = 3 + "raghad"
        except TypeError as e:
            print(f"Caught TypeError: {e}")
    else:
        print("Operation completed successfully")
        
def test_error_types():
    op = [0,1,2,3,4]
    for i in op:
        print("Testing operation",i)
        garden_operations(i) 
    print()
    print("All error types tested successfully!")
    try :
        number=int(input("input what you want"))
        x = number/0
    except ValueError as e:
        print(f"Caught ValueError: {e}")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")

    try:
        number=int(input("input what you want"))
        x = number/0
    except(ValueError, ZeroDivisionError) as e:
            print(f"Caught Error: {e}")

if __name__ =="__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()