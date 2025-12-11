def check_temperature(temp_str):
    """
    Validates a temperature input string and prints the result.

    The function attempts to convert the input string to an integer
    and checks if it is within the range for plants (0 to 40°C).
    It handles invalid numeric inputs and temperatures
    that are too high or too low.

    Args:
        temp_str (str): Temperature input as a string.

    Returns:
        int: Returns the temperature as an integer if valid.
    """
    try:
        temperature = int(temp_str)
        if temperature > 40:
            print(f"Error: {temp_str}°C is too hot for plants (max 40°C)")
        elif temperature < 0:
            print(f"Error: {temp_str}°C is too cold for plants (min 0°C)")
        else:
            print(f"Temperature {temp_str}°C is perfect for plants!")
            return temperature
    except Exception:
        print(f"Error: '{temp_str}' is not a valid number")


def test_temperature_input():
    """
    Demonstrates the check_temperature() function with multiple test cases.

    Tests include:
    - Valid input: "25"
    - Invalid input: "abc"
    - Extreme high value: "100"
    - Extreme low value: "-50"

    This function shows that the program continues running without crashing
    despite invalid inputs.
    """
    print("=== Garden Temperature Checker ===\n")
    print("Testing temperature: 25")
    check_temperature("25")
    print("\nTesting temperature: abc")
    check_temperature("abc")
    print("\nTesting temperature: 100")
    check_temperature("100")
    print("\nTesting temperature: -50")
    check_temperature("-50")
    print("\nAll tests completed - program didn't crash!")
