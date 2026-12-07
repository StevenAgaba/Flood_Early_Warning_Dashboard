class RiskPredictor:
    """
    RiskPredictor is responsible for calculating flood
    risk scores and classifying flood risk levels.

    The class combines rainfall and river-level measurements
    to estimate flood severity and support anticipatory
    action decision making.
    """

    def __init__(self):
        """
        Initializes the RiskPredictor object.
        """
        self.__risk_score = 0

    def calculate_risk_score(self, rainfall, river_level):
        """
        Calculates a flood risk score using rainfall and
        river-level measurements.

        Parameters:
        rainfall (float): Rainfall measurement in millimetres.
        river_level (float): River water level in metres.

        Returns:
        float: Calculated flood risk score.
        """

        self.__risk_score = (
            rainfall * 0.6
        ) + (
            river_level * 10
        )

        return self.__risk_score

    def classify_risk(self):
        """
        Classifies the calculated flood risk score into a
        predefined risk category.

        Returns:
        str: Flood risk level.
        """

        if self.__risk_score >= 180:
            return "Extreme"

        elif self.__risk_score >= 130:
            return "High"

        elif self.__risk_score >= 80:
            return "Moderate"

        else:
            return "Low"