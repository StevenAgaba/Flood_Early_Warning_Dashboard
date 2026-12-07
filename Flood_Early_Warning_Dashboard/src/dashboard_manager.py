from risk_predictor import RiskPredictor
from alert_generator import AlertGenerator


class DashboardManager:
    """
    Coordinates flood risk assessment activities by
    integrating risk prediction and alert generation.
    """

    def __init__(self):
        """
        Initializes system components required for
        flood risk assessment.
        """

        self.predictor = RiskPredictor()
        self.alert_generator = AlertGenerator()

    def run_assessment(self, rainfall, river_level):
        """
        Performs a complete flood risk assessment.

        Parameters:
        rainfall (float): Rainfall amount in mm.
        river_level (float): River level in metres.

        Returns:
        tuple: Risk score, risk category and alert.
        """

        score = self.predictor.calculate_risk_score(
            rainfall,
            river_level
        )

        risk_level = self.predictor.classify_risk()

        alert = self.alert_generator.generate_alert(
            risk_level
        )

        return score, risk_level, alert