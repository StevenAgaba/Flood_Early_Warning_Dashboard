from flood_indicator import FloodIndicator


class RiverLevelIndicator(FloodIndicator):
    """
    Represents river water level measurements used
    for flood monitoring.
    """

    def __init__(self, river_level):
        """
        Initializes the river level indicator.

        Parameters:
        river_level (float): River level in metres.
        """
        self.__river_level = river_level

    def get_river_level(self):
        """
        Returns the river level value.
        """
        return self.__river_level

    def set_river_level(self, river_level):
        """
        Updates the river level value.
        """
        self.__river_level = river_level

    def calculate_risk(self):
        """
        Determines flood risk based on river level.
        """

        if self.__river_level >= 8:
            return "Extreme"
        elif self.__river_level >= 6:
            return "High"
        elif self.__river_level >= 4:
            return "Moderate"
        else:
            return "Low"

    def display_info(self):
        """
        Returns river level information.
        """
        return f"River Level: {self.__river_level} m"