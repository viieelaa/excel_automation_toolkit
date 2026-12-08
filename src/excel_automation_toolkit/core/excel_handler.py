
from pathlib import Path

import pandas as pd


class ExcelHandler:
    """Handles basic Excel file operations."""

    @staticmethod
    def read_excel(file_path: str, sheet_name=0) -> pd.DataFrame:
        """
        Read an Excel file and return its contents as a DataFrame.
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        return pd.read_excel(path, sheet_name=sheet_name)

    @staticmethod
    def write_excel(data: pd.DataFrame, file_path: str, sheet_name: str = "Sheet1") -> None:
        """
        Write a DataFrame to an Excel file.
        """
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        data.to_excel(path, sheet_name=sheet_name, index=False)

    @staticmethod
    def get_sheet_names(file_path: str) -> list[str]:
        """
        Return the names of all sheets in an Excel file.
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        excel_file = pd.ExcelFile(path)
        return excel_file.sheet_names
