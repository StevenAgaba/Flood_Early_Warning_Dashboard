from abc import ABC, abstractmethod


class FloodIndicator(ABC):
    """
    Abstract base class for all flood monitoring indicators.

    The class defines the common methods that all flood
    indicator subclasses must implement.
    """

    @abstractmethod
    def calculate_risk(self):
        """
        Calculates the flood risk level for the indicator.
        """
        pass

    @abstractmethod
    def display_info(self):
        """
        Displays information about the indicator.
        """
        pass