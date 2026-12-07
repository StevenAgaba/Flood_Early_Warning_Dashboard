from flood_indicator import FloodIndicator


class RainfallIndicator(FloodIndicator):
    """
    Represents rainfall measurements used in flood
    risk assessment.
    """

    def __init__(self, rainfall_amount):
        """
        Initializes the rainfall indicator.

        Parameters:
        rainfall_amount (float): Rainfall measurement in mm.
        """
        self.__rainfall_amount = rainfall_amount

    def get_rainfall(self):
        """
        Returns the rainfall value.
        """
        return self.__rainfall_amount

    def set_rainfall(self, rainfall_amount):
        """
        Updates the rainfall value.
        """
        self.__rainfall_amount = rainfall_amount

    def calculate_risk(self):
        """
        Determines flood risk based on rainfall thresholds.
        """

        if self.__rainfall_amount >= 200:
            return "Extreme"
        elif self.__rainfall_amount >= 150:
            return "High"
        elif self.__rainfall_amount >= 100:
            return "Moderate"
        else:
            return "Low"

    def display_info(self):
        """
        Returns rainfall information.
        """
        return f"Rainfall Amount: {self.__rainfall_amount} mm"