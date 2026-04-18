def input_temperature(temp_str: str) -> int:
    temp: int = int(temp_str)
    if not (0 <= temp):
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    elif not (temp <= 40):
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    return temp


def test_temperature() -> None:
    try:
        print("Input data is '25'")
        temp: int = input_temperature('25')
        print(f"Temperature is now {temp}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    try:
        print("Input data is 'abc'")
        input_temperature("abc")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    try:
        print("Input data is '100'")
        input_temperature("100")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    try:
        print("Input data is '-50'")
        input_temperature("-50")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature()
    print()
    print("All test completed - the program didn't crash!")
