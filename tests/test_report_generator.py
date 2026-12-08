
import pandas as pd

from src.excel_automation_toolkit.reporting.report_generator import ReportGenerator


def test_export_to_csv(tmp_path):
    data = pd.DataFrame({
        "Name": ["Alice", "Bob"],
        "Age": [25, 30]
    })

    file_path = tmp_path / "reports" / "report.csv"

    ReportGenerator.export_to_csv(data, str(file_path))

    assert file_path.exists()

    result = pd.read_csv(file_path)

    pd.testing.assert_frame_equal(data, result)


def test_export_summary_to_excel(tmp_path):
    data = pd.DataFrame({
        "Age": [20, 30, 40]
    })

    file_path = tmp_path / "reports" / "summary.xlsx"

    ReportGenerator.export_summary_to_excel(data, str(file_path))

    assert file_path.exists()

    result = pd.read_excel(file_path, index_col=0)

    assert result.loc["mean", "Age"] == 30


def test_generate_text_report():
    data = pd.DataFrame({
        "Name": ["Alice", None, "Bob"],
        "Age": [25, 30, 35]
    })

    report = ReportGenerator.generate_text_report(data)

    assert "Number of rows: 3" in report
    assert "Number of columns: 2" in report
    assert "- Name: 1" in report
    assert "- Age: 0" in report
