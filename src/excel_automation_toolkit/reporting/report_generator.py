
from pathlib import Path

import pandas as pd


class ReportGenerator:
    """Generates reports from DataFrames."""

    @staticmethod
    def export_to_csv(data: pd.DataFrame, file_path: str) -> None:
        """Export a DataFrame to a CSV file."""
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        data.to_csv(path, index=False)

    @staticmethod
    def export_summary_to_excel(
        data: pd.DataFrame,
        file_path: str,
        sheet_name: str = "Summary"
    ) -> None:
        """Export descriptive statistics to an Excel file."""
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        summary = data.describe(include="all")
        summary.to_excel(path, sheet_name=sheet_name)

    @staticmethod
    def generate_text_report(data: pd.DataFrame) -> str:
        """Generate a text report with basic DataFrame information."""
        report = [
            "DATA ANALYSIS REPORT",
            "=" * 40,
            f"Number of rows: {len(data)}",
            f"Number of columns: {len(data.columns)}",
            "",
            "Column names:"
        ]

        for column in data.columns:
            report.append(f"- {column}")

        report.extend([
            "",
            "Missing values:",
        ])

        for column, missing in data.isna().sum().items():
            report.append(f"- {column}: {missing}")

        return "\n".join(report)
