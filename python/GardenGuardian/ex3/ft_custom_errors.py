class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)

class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)

class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        raise PlantError("The tomato plant is wilting!")
    elif operation_number == 1:
        raise WaterError("Not enough water in the tank!")

def test_custom_errors() -> None:
    print("Testing PlantError...")
    try:
        garden_operations(0)
    except PlantError as x:
        print(f"Caught PlantError: {x}")

    print("\nTesting WaterError...")
    try:
        garden_operations(1)
    except WaterError as x:
        print(f"Caught WaterError: {x}")
        
    print("\nTesting catching all garden errors...")
    for i in range(2):
        try:
            garden_operations(i)
        except GardenError as x:
            print(f"Caught GardenError: {x}")

if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")
    test_custom_errors()
    print("\nAll custom error types work correctly!")
