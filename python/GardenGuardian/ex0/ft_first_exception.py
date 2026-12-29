def input_temperature(temp_str: str) -> int:
    result = int(temp_str)
    return result


def test_temperature(data: str) -> None:
    print(f"\nInput data is ’{data}’")
    try:
        result = input_temperature(data)
        print(f"Temperature is now {result}°C")
    except ValueError as x:
        print("Caught input_temperature error: ", x)



if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature("25")
    test_temperature("Abc")
    print("\nAll tests completed - program didn’t crash!")
