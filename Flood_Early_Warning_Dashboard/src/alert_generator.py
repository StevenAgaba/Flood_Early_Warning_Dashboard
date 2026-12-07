class AlertGenerator:
    """
    Generates preparedness recommendations based
    on predicted flood risk levels.
    """

    def generate_alert(self, risk_level):
        """
        Returns an alert message corresponding to
        a given flood risk level.

        Parameters:
        risk_level (str): Flood risk classification.

        Returns:
        str: Preparedness recommendation.
        """

        alerts = {

            "Low": "Continue routine monitoring.",

            "Moderate": "Prepare response teams and monitor flood indicators closely.",

            "High": "Activate preparedness measures and notify local authorities.",

            "Extreme": "Issue emergency warnings and prepare for evacuation."
        }

        return alerts.get(
            risk_level,
            "Unknown Risk Level"
        )