# Excel Automation Toolkit

A Python toolkit for Excel automation, data cleaning, statistical analysis, and report generation.

## Overview

Excel Automation Toolkit is a Python project designed to simplify common Excel data-processing tasks. It provides a modular structure to read, clean, transform, analyze, and export spreadsheet data.

The project uses **Pandas** for data manipulation and **OpenPyXL** for Excel file handling.

## Features

- **Excel handling:** Read Excel files, write DataFrames to Excel, and retrieve sheet names.
- **Data cleaning:** Remove duplicate rows, remove empty rows, clean whitespace, and fill missing values.
- **Data analysis:** Generate descriptive statistics, summarize numeric columns, count values, and calculate correlations.
- **Data formatting:** Rename columns, standardize column names, sort data, and round numeric values.
- **Report generation:** Export processed data to CSV and Excel, and generate text summaries.
- **Automated testing:** Unit tests using Pytest.

## Project Structure

```text
excel_automation_toolkit/
│
├── data/
│   ├── input/
│   │   └── ventas_prueba.xlsx
│   └── output/
│
├── src/
│   └── excel_automation_toolkit/
│       ├── analysis/
│       ├── cleaning/
│       ├── core/
│       ├── formatting/
│       └── reporting/
│
├── tests/
│
├── create_sample.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or newer
- pandas
- openpyxl
- pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/viieelaa/excel_automation_toolkit.git
cd excel_automation_toolkit
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

The project includes a sample Excel file in `data/input/`.

To generate a new sample file:

```bash
python create_sample.py
```

Run the main pipeline:

```bash
python main.py
```

The pipeline reads the input spreadsheet, cleans and processes the data, performs statistical analysis, and exports the results to `data/output/`.

### Generated files

The pipeline generates the following outputs:

- `ventas_limpias.xlsx` — Cleaned and processed data in Excel format.
- `ventas_limpias.csv` — Cleaned and processed data in CSV format.
- `resumen_estadistico.xlsx` — Statistical summary.
- `estadisticas.xlsx` — Statistical analysis results.
- `correlaciones.xlsx` — Correlation analysis.

## Running Tests

Run the test suite from the project root:

```bash
python -m pytest
```

## Technologies

- **Python** — Main programming language.
- **Pandas** — Data manipulation and analysis.
- **OpenPyXL** — Excel file reading and writing.
- **Pytest** — Automated testing.

## Project Status

**Version:** 0.1.0

This project is an initial version. More features and improvements may be added in future releases.

## Future Improvements

- Support for additional input and output formats.
- More advanced data-cleaning operations.
- Customizable reports and Excel formatting.
- Command-line arguments for configurable processing.
- Additional unit tests and documentation.

## License

No license has been specified yet.
