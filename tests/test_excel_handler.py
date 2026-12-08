
import pandas as pd
import pytest

from src.excel_automation_toolkit.core.excel_handler import ExcelHandler


def test_write_and_read_excel(tmp_path):
    # Arrange: create sample data
    data = pd.DataFrame({
        "Name": ["Alice", "Bob"],
        "Age": [25, 30]
    })

    file_path = tmp_path / "test.xlsx"

    # Act: write and read the Excel file
    ExcelHandler.write_excel(data, str(file_path))
    result = ExcelHandler.read_excel(str(file_path))

    # Assert: check that the data is preserved
    pd.testing.assert_frame_equal(data, result)


def test_get_sheet_names(tmp_path):
    data = pd.DataFrame({
        "Name": ["Alice", "Bob"]
    })

    file_path = tmp_path / "test.xlsx"

    ExcelHandler.write_excel(data, str(file_path), sheet_name="People")

    sheet_names = ExcelHandler.get_sheet_names(str(file_path))

    assert sheet_names == ["People"]


def test_read_nonexistent_file():
    with pytest.raises(FileNotFoundError):
        ExcelHandler.read_excel("nonexistent_file.xlsx")
