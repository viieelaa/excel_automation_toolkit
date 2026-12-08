
import pandas as pd
import pytest

from src.excel_automation_toolkit.formatting.formatter import Formatter


def test_rename_columns():
    data = pd.DataFrame({
        "Name": ["Alice", "Bob"],
        "Age": [25, 30]
    })

    result = Formatter.rename_columns(
        data,
        {"Name": "Nombre", "Age": "Edad"}
    )

    assert list(result.columns) == ["Nombre", "Edad"]


def test_sort_by_column():
    data = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [30, 20, 40]
    })

    result = Formatter.sort_by_column(data, "Age")

    assert result["Age"].tolist() == [20, 30, 40]


def test_sort_by_column_descending():
    data = pd.DataFrame({
        "Age": [30, 20, 40]
    })

    result = Formatter.sort_by_column(data, "Age", ascending=False)

    assert result["Age"].tolist() == [40, 30, 20]


def test_sort_by_invalid_column():
    data = pd.DataFrame({
        "Age": [20, 30]
    })

    with pytest.raises(ValueError):
        Formatter.sort_by_column(data, "Salary")


def test_standardize_column_names():
    data = pd.DataFrame({
        "First Name": ["Alice"],
        "LAST NAME": ["Smith"],
        " Age ": [25]
    })

    result = Formatter.standardize_column_names(data)

    assert list(result.columns) == [
        "first_name",
        "last_name",
        "age"
    ]


def test_round_numeric_columns():
    data = pd.DataFrame({
        "Price": [12.5678, 20.1234],
        "Quantity": [2, 3],
        "Name": ["Apple", "Banana"]
    })

    result = Formatter.round_numeric_columns(data, decimals=2)

    assert result["Price"].tolist() == [12.57, 20.12]
    assert result["Quantity"].tolist() == [2, 3]
