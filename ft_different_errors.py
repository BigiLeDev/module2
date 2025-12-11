def garden_operations(type: str):
    """Demonstrates common Python errors based on input type."""
    if type == "ValueError":
        try:
            int("abc")
        except ValueError as e:
            return e
    if type == "ZeroDivision":
        try:
            number = 10 / 0
            number += 1
        except ZeroDivisionError as e:
            return e
    if type == "FileNotFound":
        try:
            open("test.txt")
        except FileNotFoundError as e:
            return e
    if type == "KeyError":
        try:
            dico = {}
            dico["erreur"]
        except KeyError as e:
            return e


def test_error_types():
    """Runs all error type demonstrations."""
    print("=== Garden Error Types Demo ===\n")
    print("Testing ValueError...")
    print(f"Caught ValueError: {garden_operations("ValueError")}")
    print("\nTesting ZeroDivisionError...")
    print(f"Caught ZeroDivisionError: {garden_operations("ZeroDivision")}")
    print("\nTesting FileNotFoundError...")
    print(f"Caught FileNotFoundError: {garden_operations("FileNotFound")}")
    print("\nTesting KeyError...")
    print(f"Caught KeyError: {garden_operations("KeyError")}")
    print("\nTesting multiple errors together...")
    try:
        open("test.txt")
        number = int("abc")
        number += 1
    except (FileNotFoundError, ValueError):
        print("Caught an error, ", end="")
    print("but program continues!")
    print("\nALL error types tested successfully!")
