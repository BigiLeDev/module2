class GardenError(Exception):
    """
    Base exception for all garden-related errors.
    Used to group plant and watering problems under a single error type.
    """
    def __init__(self, message="Garden error"):
        super().__init__(message)


class PlantError(GardenError):
    """
    Exception raised when something goes wrong with a plant.
    Inherits from GardenError so it can be caught individually
    or as part of all garden-related exceptions.
    """
    def __init__(self, message="The tomato plant is wilting!"):
        super().__init__(message)


class WaterError(GardenError):
    """
    Exception raised when there is a watering-related problem.
    Inherits from GardenError for unified error handling.
    """
    def __init__(self, message="Not enough water in the tank!"):
        super().__init__(message)


def test():
    """
    Demonstrates raising and catching custom garden errors.
    Shows:
    - Specific error handling (PlantError, WaterError)
    - General error handling through GardenError
    - That custom exceptions behave like built-in ones
    """
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing PlantError...")
    try:
        raise PlantError()
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print("\nTesting WaterError...")
    try:
        raise WaterError()
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print("\nTesting catching all garden errors...")
    try:
        raise PlantError()
    except GardenError as e:
        print(f"Caught a garden error: {e}")
    try:
        raise WaterError()
    except GardenError as e:
        print(f"Caught a garden error: {e}")
    print("\nAll custom error types work correctly!")
