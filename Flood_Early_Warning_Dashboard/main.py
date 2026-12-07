import os
import sys
import pandas as pd

# Get project root directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Add src folder to Python path
sys.path.append(os.path.join(BASE_DIR, "src"))

from data_collector import DataCollector
from dashboard_manager import DashboardManager


def main():

    # Load flood dataset
    csv_path = os.path.join(BASE_DIR, "data", "flood_data.csv")

    collector = DataCollector(csv_path)
    data = collector.load_data()

    # Create dashboard manager
    manager = DashboardManager()

    # Store results
    results = []

    # Process all records
    for index, row in data.iterrows():

        score, risk, alert = manager.run_assessment(
            row["Rainfall"],
            row["RiverLevel"]
        )

        results.append({
            "Date": row["Date"],
            "Rainfall": row["Rainfall"],
            "RiverLevel": row["RiverLevel"],
            "RiskScore": score,
            "RiskLevel": risk,
            "Alert": alert
        })

    # Create results dataframe
    results_df = pd.DataFrame(results)

    print("\nFLOOD RISK ASSESSMENT RESULTS")
    print("=" * 80)
    print(results_df)

    # Save results
    results_file = os.path.join(
    BASE_DIR,
    "data",
    "flood_risk_results.csv"
    )

    results_df.to_csv(
    results_file,
    index=False
    )

    print("\nAnalysis completed successfully.")
    print(f"Results saved to: {results_file}")


if __name__ == "__main__":
    main()