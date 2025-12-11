def check_plant_health(plant_name, water_level, sunlight_hours):
    """
    Check the health requirements for a plant and raise errors if invalid.

    Args:
        plant_name (str): Name of the plant (must not be empty or None).
        water_level (int): Water level from 1 to 10.
        sunlight_hours (int): Sunlight exposure from 2 to 12 hours.

    Raises:
        ValueError: If any input value is invalid.

    Returns:
        str: A success message if all checks pass.
    """
    if not plant_name:
        raise ValueError("Error: Plant name cannot be empty!")
    if water_level > 10:
        raise ValueError(f"Error: Water level {water_level} "
                         "is too high (max 10)")
    if water_level < 1:
        raise ValueError(f"Error: Water level {water_level} "
                         "is too low (min 1)")
    if sunlight_hours < 2:
        raise ValueError(f"Error: Sunlight hours {sunlight_hours} "
                         "is too low (min 2)")
    if sunlight_hours > 12:
        raise ValueError(f"Error: Sunlight hours {sunlight_hours} "
                         "is too high (max 12)")
    return f"Plant '{plant_name}' is healthy!"


def test_plant_checks():
    """
    Test various scenarios for plant health checking, demonstrating:
    - Valid values (no error)
    - Empty plant name error
    - Water level error
    - Sunlight hours error
    - Proper error catching with readable messages
    """
    print("=== Garden Plant Health Checker ===\n")
    print("Testing good values...")
    try:
        print(check_plant_health("tomato", 5, 5))
    except ValueError as e:
        print(e)
    print("\nTesting empty plant name...")
    try:
        check_plant_health("", 5, 5)
    except ValueError as e:
        print(e)
    print("\nTesting bad water level...")
    try:
        check_plant_health("tomato", 15, 5)
    except ValueError as e:
        print(e)
    print("\nTesting bad sunlight hours...")
    try:
        check_plant_health("tomato", 5, 0)
    except ValueError as e:
        print(e)
    print("\nAll error raising tests completed!")
