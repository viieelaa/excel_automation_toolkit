
import pandas as pd

from src.excel_automation_toolkit.cleaning.cleaner import Cleaner


def test_remove_duplicates():
    data = pd.DataFrame({
        "Name": ["Alice", "Bob", "Alice"],
        "Age": [25, 30, 25]
    })

    result = Cleaner.remove_duplicates(data)

    assert len(result) == 2
    assert result.iloc[0]["Name"] == "Alice"
    assert result.iloc[1]["Name"] == "Bob"


def test_remove_empty_rows():
    data = pd.DataFrame({
        "Name": ["Alice", None, "Bob"],
        "Age": [25, None, 30]
    })

    result = Cleaner.remove_empty_rows(data)

    assert len(result) == 2


def test_clean_whitespace():
    data = pd.DataFrame({
        "Name": [" Alice ", "Bob  "],
        "City": [" Madrid", " Barcelona "]
    })

    result = Cleaner.clean_whitespace(data)

    assert result.iloc[0]["Name"] == "Alice"
    assert result.iloc[1]["Name"] == "Bob"
    assert result.iloc[0]["City"] == "Madrid"
    assert result.iloc[1]["City"] == "Barcelona"


def test_fill_missing_values():
    data = pd.DataFrame({
        "Name": ["Alice", None, "Bob"],
        "Age": [25, None, 30]
    })

    result = Cleaner.fill_missing_values(data, "Unknown")

    assert result.iloc[1]["Name"] == "Unknown"
    assert result.iloc[1]["Age"] == "Unknown"
