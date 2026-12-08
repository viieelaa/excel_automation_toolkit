
import pandas as pd


class Analyzer:
    """Provides data analysis operations."""

    @staticmethod
    def get_summary(data: pd.DataFrame) -> pd.DataFrame:
        """Return descriptive statistics for the DataFrame."""
        return data.describe(include="all")

    @staticmethod
    def get_numeric_summary(data: pd.DataFrame) -> pd.DataFrame:
        """Return basic statistics for numeric columns."""
        numeric_data = data.select_dtypes(include="number")

        if numeric_data.empty:
            return pd.DataFrame()

        return pd.DataFrame({
            "sum": numeric_data.sum(),
            "mean": numeric_data.mean(),
            "min": numeric_data.min(),
            "max": numeric_data.max()
        })

    @staticmethod
    def count_values(data: pd.DataFrame, column: str) -> pd.Series:
        """Count the occurrences of each value in a column."""
        if column not in data.columns:
            raise ValueError(f"Column not found: {column}")

        return data[column].value_counts()

    @staticmethod
    def get_correlations(data: pd.DataFrame) -> pd.DataFrame:
        """Calculate correlations between numeric columns."""
        numeric_data = data.select_dtypes(include="number")

        if numeric_data.empty:
            return pd.DataFrame()

        return numeric_data.corr()
