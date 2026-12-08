
import pandas as pd


class Cleaner:
    """Provides data cleaning operations."""

    @staticmethod
    def remove_duplicates(data: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicated rows."""
        return data.drop_duplicates().reset_index(drop=True)

    @staticmethod
    def remove_empty_rows(data: pd.DataFrame) -> pd.DataFrame:
        """Remove rows where all values are empty."""
        return data.dropna(how="all").reset_index(drop=True)

    @staticmethod
    def clean_whitespace(data: pd.DataFrame) -> pd.DataFrame:
        """Remove leading and trailing spaces from text columns."""
        cleaned_data = data.copy()

        for column in cleaned_data.select_dtypes(include=["object", "string"]).columns:
            cleaned_data[column] = cleaned_data[column].apply(
                lambda value: value.strip() if isinstance(value, str) else value
            )

        return cleaned_data

    @staticmethod
    def fill_missing_values(data: pd.DataFrame, value) -> pd.DataFrame:
        """Replace missing values with a specified value."""
        cleaned_data = data.copy()

        for column in cleaned_data.columns:
            if cleaned_data[column].isna().any():
                cleaned_data[column] = cleaned_data[column].astype("object")

        return cleaned_data.fillna(value)

