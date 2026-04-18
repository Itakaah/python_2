def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    try:
        print("Input data is '25'")
        temp: int = input_temperature('25')
        print(f"Temperature is now {temp}°C")
    except ValueError as e:
        print(f"Caught input_temperature error : {e}")
    print()
    try:
        print("Input data is 'abc'")
        input_temperature("abc")
    except ValueError as e:
        print(f"Caught input_temperature error : {e}")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature()
    print()
    print("All test completed - the program didn't crash!")
