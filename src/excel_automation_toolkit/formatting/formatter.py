
import pandas as pd


class Formatter:
    """Provides DataFrame formatting operations."""

    @staticmethod
    def rename_columns(data: pd.DataFrame, mapping: dict) -> pd.DataFrame:
        """Rename columns using a dictionary."""
        return data.rename(columns=mapping)

    @staticmethod
    def sort_by_column(
        data: pd.DataFrame,
        column: str,
        ascending: bool = True
    ) -> pd.DataFrame:
        """Sort DataFrame by a specified column."""
        if column not in data.columns:
            raise ValueError(f"Column not found: {column}")

        return data.sort_values(
            by=column,
            ascending=ascending
        ).reset_index(drop=True)

    @staticmethod
    def standardize_column_names(data: pd.DataFrame) -> pd.DataFrame:
        """Convert column names to lowercase and replace spaces with underscores."""
        result = data.copy()

        result.columns = [
            str(column).strip().lower().replace(" ", "_")
            for column in result.columns
        ]

        return result

    @staticmethod
    def round_numeric_columns(
        data: pd.DataFrame,
        decimals: int = 2
    ) -> pd.DataFrame:
        """Round all numeric columns to a specified number of decimals."""
        result = data.copy()

        numeric_columns = result.select_dtypes(include="number").columns

        result[numeric_columns] = result[numeric_columns].round(decimals)

        return result
