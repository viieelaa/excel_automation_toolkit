
from pathlib import Path

from src.excel_automation_toolkit.core.excel_handler import ExcelHandler
from src.excel_automation_toolkit.cleaning.cleaner import Cleaner
from src.excel_automation_toolkit.analysis.analyzer import Analyzer
from src.excel_automation_toolkit.formatting.formatter import Formatter
from src.excel_automation_toolkit.reporting.report_generator import ReportGenerator


def main():
    # Define input and output paths
    input_path = Path("data/input/ventas_prueba.xlsx")
    output_dir = Path("data/output")

    output_dir.mkdir(parents=True, exist_ok=True)

    print("Starting Excel Automation Toolkit...")

    # 1. Read Excel file
    print("\n1. Reading Excel file...")
    data = ExcelHandler.read_excel(input_path)

    print(f"Loaded {len(data)} rows and {len(data.columns)} columns.")

    # 2. Clean data
    print("\n2. Cleaning data...")
    data = Cleaner.remove_empty_rows(data)
    data = Cleaner.clean_whitespace(data)
    data = Cleaner.remove_duplicates(data)
    data = Cleaner.fill_missing_values(data, 0)

    print(f"Data cleaned. Remaining rows: {len(data)}")

    # 3. Format data
    print("\n3. Formatting data...")
    data = Formatter.standardize_column_names(data)
    data = Formatter.sort_by_column(data, "ventas", ascending=False)

    # 4. Analyze data
    print("\n4. Analyzing data...")
    summary = Analyzer.get_numeric_summary(data)
    correlations = Analyzer.get_correlations(data)

    # 5. Generate reports
    print("\n5. Generating reports...")

    ExcelHandler.write_excel(
        data,
        output_dir / "ventas_limpias.xlsx",
        sheet_name="Clean Data"
    )

    ReportGenerator.export_to_csv(
        data,
        output_dir / "ventas_limpias.csv"
    )

    ReportGenerator.export_summary_to_excel(
        data,
        output_dir / "resumen_estadistico.xlsx"
    )

    ReportGenerator.generate_text_report(data)

    ExcelHandler.write_excel(
        summary,
        output_dir / "estadisticas.xlsx",
        sheet_name="Statistics"
    )

    ExcelHandler.write_excel(
        correlations,
        output_dir / "correlaciones.xlsx",
        sheet_name="Correlations"
    )

    print("\nAutomation completed successfully!")
    print(f"Results saved in: {output_dir}")


if __name__ == "__main__":
    main()
