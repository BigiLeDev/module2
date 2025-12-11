class GardenError(Exception):
    """Base exception for all garden-related errors."""
    def __init__(self, message=""):
        super().__init__(message)


class PlantNameError(GardenError):
    """Raised when attempting to add a plant with an empty name."""
    def __init__(self):
        super().__init__("Error adding plant: Plant name cannot be empty!")


class WaterError(GardenError):
    """Raised when a plant's water level is outside acceptable limits.

    Args:
        name (str): The plant's name.
        level (int): The current water level.
        limit (str): Description of the limit reached (e.g., 'high (max 10)').
    """
    def __init__(self, name, level, limit):
        super().__init__(f"Error checking {name}: Water level "
                         f"{level} is too {limit}")


class PlantSunError(GardenError):
    """Raised when a plant's sunlight exposure is outside acceptable limits.

    Args:
        name (str): The plant's name.
        level (int): The current sunlight hours.
        limit (str): Description of the limit reached.
    """
    def __init__(self, name, level, limit):
        super().__init__(f"Error checking {name}: Sunlight hours "
                         f"{level} is too {limit}")


class WaterLevelError(GardenError):
    """Raised when the water level used to water plants is invalid.

    Args:
        level (int): The invalid water level (must be >= 1).
    """
    def __init__(self, level):
        super().__init__(f"Error: invalid water level {level} (min 1)")


class Plant:
    """Represents a plant with water and sunlight attributes.

    Attributes:
        name (str): Plant name.
        water_level (int): Current water level.
        sun_hours (int): Sunlight exposure in hours.
    """
    def __init__(self, name, water_level, sunlight_hours):
        self.name = name
        self.water_level = water_level
        self.sun_hours = sunlight_hours

    def water(self, water_level):
        """Increase the plant's water level.

        Args:
            water_level (int): Amount of water to add.
        """
        self.water_level += water_level


class GardenManager:
    """Handles plant registration, watering, and health checking."""
    def __init__(self):
        self.plants = []

    @staticmethod
    def check_plant_name(name):
        """Validate that the plant name is not empty.

        Raises:
            PlantNameError: If the name is empty.
        """
        if not name:
            raise PlantNameError()

    def add_plant(self, name, water, sunlight):
        """Add a plant to the garden.

        Args:
            name (str): Plant name.
            water (int): Initial water level.
            sunlight (int): Initial sunlight exposure.
        """
        try:
            self.check_plant_name(name)
            self.plants.append(Plant(name, water, sunlight))
            print(f"Added {name} successfully")
        except PlantNameError as e:
            print(e)

    @staticmethod
    def check_water_level(level):
        """Validate the given water level.

        Args:
            level (int): Water level to validate.

        Raises:
            WaterLevelError: If level < 1.
        """
        if level < 1:
            raise WaterLevelError(level)

    def water_plants(self, water_level):
        """Water all registered plants safely.

        Args:
            water_level (int): Amount of water to add to each plant.
        """
        print("\nWatering plants...")
        print("Opening watering system")
        try:
            self.check_water_level(water_level)
            for plant in self.plants:
                plant.water(water_level)
                print(f"Watering {plant.name} - success")
        except GardenError as e:
            print(e)
        finally:
            print("Closing watering system (cleanup)")

    @staticmethod
    def check_plant_level(plant):
        """Check if a plant is within safe water and sunlight levels.

        Args:
            plant (Plant): Plant instance to validate.

        Raises:
            WaterError: If water level < 1 or > 10.
            PlantSunError: If sunlight hours < 1 or > 10.
        """
        if plant.water_level > 10:
            raise WaterError(plant.name, plant.water_level, "high (max 10)")
        if plant.water_level < 1:
            raise WaterError(plant.name, plant.water_level, "low (min 1)")
        if plant.sun_hours > 10:
            raise PlantSunError(plant.name, plant.sun_hours, "high (max 10)")
        if plant.sun_hours < 1:
            raise PlantSunError(plant.name, plant.sun_hours, "low (min 1)")

    def check_plants_health(self):
        """Check the health of all plants in the garden."""
        print("\nChecking plant heath...")
        try:
            for plant in self.plants:
                self.check_plant_level(plant)
                print(f"{plant.name}: healthy (water: {plant.water_level}, "
                      f"sun: {plant.sun_hours})")
        except GardenError as e:
            print(e)


if __name__ == "__main__":
    manager = GardenManager()
    print("=== Garden Management System ===\n")
    print("Adding plants to garden...")
    manager.add_plant("tomato", 4, 8)
    manager.add_plant("lettuce", 14, 8)
    manager.add_plant("", 4, 8)
    manager.water_plants(1)
    manager.check_plants_health()
    print("\nTesting error recovery...")
    try:
        raise GardenError("Not enough water in tank")
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    print("System recovered and continuing...")
    print("Garden management system test complete!")
