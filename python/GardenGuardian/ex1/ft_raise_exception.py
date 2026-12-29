def input_temperature(temp_str: str) -> int:
    result = int(temp_str)
    if result > 40:
        raise ValueError(f"Caught input_temperature error:"
                         f" {result}°C is too hot for plants (max 40°C)")
    elif result < 0:
        raise ValueError(f"Caught input_temperature error:"
                         f" {result}°C is too cold for plants (min 0°C)")
    return result


def test_temperature(data: str) -> None:
    print(f"\nInput data is ’{data}’")

    try:
        result = input_temperature(data)
        print(f"Temperature is now {result}°C")

    except ValueError as x:
        print("Caught input_temperature error: ", x)


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    test_temperature("25")
    test_temperature("abc")
    test_temperature("100")
    test_temperature("-50")
    print("\nAll tests completed - program didn’t crash!")
