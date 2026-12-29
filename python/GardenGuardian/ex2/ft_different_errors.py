def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")

    elif operation_number == 1:
        a = 10
        b = 0
        y = a // b

    elif operation_number == 2:
        open("test.txt", "r")

    elif operation_number == 3:
        x = "abs"
        y = x + 12
    elif operation_number == 4:
        a = 1
        b = 2
        y = a + b

def test_error_types(cass: int) -> None:
    try:
        garden_operations(cass)
    except ValueError as x:
        print("Caught ValueError:", x)

    except ZeroDivisionError as x:
        print("Caught ZeroDivisionError:", x)

    except FileNotFoundError as x:
        print("Caught FileExistsError:", x)

    except TypeError as x:
        print("Caught TypeError:", x)
    
    else:
        print("Operation completed successfully")


if __name__ == "__main__":
    for i in range(0, 5):
        print(f"Testing operation {i}...")
        test_error_types(i)
    print()
    print("All error types tested successfully!")
                