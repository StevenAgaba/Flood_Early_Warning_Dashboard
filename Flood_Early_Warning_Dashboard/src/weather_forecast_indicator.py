from flood_indicator import FloodIndicator


class WeatherForecastIndicator(FloodIndicator):
    """
    Represents forecast rainfall information used
    for anticipatory flood risk analysis.
    """

    def __init__(self, forecast_rainfall):
        """
        Initializes forecast rainfall values.

        Parameters:
        forecast_rainfall (float): Forecast rainfall amount.
        """
        self.__forecast_rainfall = forecast_rainfall

    def get_forecast_rainfall(self):
        """
        Returns forecast rainfall values.
        """
        return self.__forecast_rainfall

    def set_forecast_rainfall(self, forecast_rainfall):
        """
        Updates forecast rainfall values.
        """
        self.__forecast_rainfall = forecast_rainfall

    def calculate_risk(self):
        """
        Determines flood risk from forecast rainfall.
        """

        if self.__forecast_rainfall >= 180:
            return "Extreme"
        elif self.__forecast_rainfall >= 130:
            return "High"
        elif self.__forecast_rainfall >= 80:
            return "Moderate"
        else:
            return "Low"

    def display_info(self):
        """
        Returns forecast rainfall information.
        """
        return f"Forecast Rainfall: {self.__forecast_rainfall} mm"