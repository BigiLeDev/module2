def water_plants(plant_list):
    """
    Water each plant in the given list while ensuring that
    the watering system is always properly closed
    even if an error occurs.

    Behavior:
    - Prints a message indicating that the watering system is opened.
    - Attempts to water each plant by printing "Watering <plant>".
    - If a plant is invalid (e.g., None), prints an error message.
    - The 'finally' block always closes the watering system.
    - Prints a success message only if no error occurred.

    Args:
        plant_list (list): A list of plant names (strings). Invalid items
                           such as None will cause an error message.
    """
    print("Opening watering system")
    failed = 0
    try:
        for plant in plant_list:
            plant[0]
            print(f"Watering {plant}")
    except Exception:
        print(f"Error: Cannot water {plant} - invalid plant!")
        failed = 1
    finally:
        print("Closing watering system (cleanup)")
        if failed == 0:
            print("Watering completed successfully!")


def test_watering_system():
    """
    Show the watering system behavior with both valid and invalid inputs.

    - First test: all plants are valid → normal watering.
    - Second test: contains an invalid plant (None) → triggers error handling.
    - Shows that cleanup always runs using the 'finally' block.
    """
    print("=== Garden Watering System ===\n")
    print("Testing normal watering...")
    water_plants(["tomato", "lettuce", "carrots"])
    print("\nTesting with error...")
    water_plants(["tomato", None])
    print("\nCleanup always happens, even with errors!")
