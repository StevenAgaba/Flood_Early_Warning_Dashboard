import pandas as pd


class DataCollector:
    """
    DataCollector is responsible for loading and managing
    flood monitoring data from external CSV files.

    The class provides methods for reading datasets and
    displaying loaded data for further processing by
    the flood risk assessment system.
    """

    def __init__(self, file_path):
        """
        Initializes the DataCollector object.

        Parameters:
        file_path (str): Path to the CSV file containing
        flood monitoring data.
        """
        self.__file_path = file_path

    def load_data(self):
        """
        Loads flood monitoring data from a CSV file.

        Returns:
        pandas.DataFrame: Loaded dataset if successful.
        None: If loading fails.
        """
        try:
            data = pd.read_csv(self.__file_path)

            print("Dataset loaded successfully.")

            return data

        except FileNotFoundError:
            print(
                f"Error: The file '{self.__file_path}' was not found."
            )

        except pd.errors.EmptyDataError:
            print(
                "Error: The selected CSV file is empty."
            )

        except pd.errors.ParserError:
            print(
                "Error: Unable to parse the CSV file."
            )

        except Exception as e:
            print(
                f"Unexpected Error: {e}"
            )

        return None

    def display_data(self):
        """
        Displays the loaded dataset.

        Returns:
        pandas.DataFrame: Loaded dataset.
        """
        data = self.load_data()

        if data is not None:
            return data

        return "No data available."