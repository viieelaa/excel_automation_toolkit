
import pandas as pd
import pytest

from src.excel_automation_toolkit.analysis.analyzer import Analyzer


def test_get_summary():
    data = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35]
    })

    result = Analyzer.get_summary(data)

    assert "Age" in result.columns
    assert result.loc["mean", "Age"] == 30


def test_get_numeric_summary():
    data = pd.DataFrame({
        "Age": [20, 30, 40],
        "Salary": [1000, 2000, 3000],
        "Name": ["Alice", "Bob", "Charlie"]
    })

    result = Analyzer.get_numeric_summary(data)

    assert result.loc["Age", "sum"] == 90
    assert result.loc["Age", "mean"] == 30
    assert result.loc["Salary", "max"] == 3000


def test_count_values():
    data = pd.DataFrame({
        "City": ["Madrid", "Barcelona", "Madrid", "Valencia"]
    })

    result = Analyzer.count_values(data, "City")

    assert result["Madrid"] == 2
    assert result["Barcelona"] == 1


def test_count_values_invalid_column():
    data = pd.DataFrame({
        "City": ["Madrid", "Barcelona"]
    })

    with pytest.raises(ValueError):
        Analyzer.count_values(data, "Country")


def test_get_correlations():
    data = pd.DataFrame({
        "Age": [10, 20, 30],
        "Salary": [1000, 2000, 3000]
    })

    result = Analyzer.get_correlations(data)

    assert result.loc["Age", "Salary"] == pytest.approx(1.0)
    assert result.loc["Age", "Age"] == pytest.approx(1.0)
