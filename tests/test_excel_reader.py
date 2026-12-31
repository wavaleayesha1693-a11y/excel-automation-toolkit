import pandas as pd
import pytest

from src.modules.excel_reader import ExcelReader


def test_read_excel(tmp_path):
    """
    Test that an Excel file is successfully read
    into a DataFrame.
    """

    test_file = tmp_path / "test.xlsx"

    test_dataframe = pd.DataFrame({
        "Name": ["Alice", "Bob"],
        "Salary": [50000, 60000]
    })

    test_dataframe.to_excel(test_file, index=False)

    excel_reader = ExcelReader()

    result = excel_reader.read_excel(test_file)

    assert isinstance(result, pd.DataFrame)
    assert result.shape == (2, 2)
    assert list(result.columns) == ["Name", "Salary"]


def test_read_invalid_excel_file(tmp_path):
    """
    Test that reading an invalid Excel file raises an exception.
    """

    test_file = tmp_path / "invalid.xlsx"
    test_file.write_text("This is not an Excel file.")

    excel_reader = ExcelReader()

    with pytest.raises(Exception):
        excel_reader.read_excel(test_file)


def test_read_excel_with_empty_data(tmp_path):
    """Test reading an Excel file with headers but no data rows."""

    test_file = tmp_path / "empty_data.xlsx"

    dataframe = pd.DataFrame(columns=["Name", "Salary"])
    dataframe.to_excel(test_file, index=False)

    excel_reader = ExcelReader()

    result = excel_reader.read_excel(test_file)

    assert isinstance(result, pd.DataFrame)
    assert result.empty
    assert list(result.columns) == ["Name", "Salary"]


def test_read_excel_with_numeric_columns(tmp_path):
    """Test reading an Excel file containing numeric columns only."""

    test_file = tmp_path / "numeric.xlsx"

    dataframe = pd.DataFrame({
        "Employee_ID": [101, 102],
        "Salary": [50000, 60000]
    })

    dataframe.to_excel(test_file, index=False)

    excel_reader = ExcelReader()

    result = excel_reader.read_excel(test_file)

    assert result.shape == (2, 2)
    assert result["Employee_ID"].tolist() == [101, 102]
    assert result["Salary"].tolist() == [50000, 60000]


def test_read_excel_preserves_column_names(tmp_path):
    """Test that column names containing spaces are preserved."""

    test_file = tmp_path / "columns.xlsx"

    dataframe = pd.DataFrame({
        "Employee Name": ["Alice", "Bob"],
        "Annual Salary": [50000, 60000]
    })

    dataframe.to_excel(test_file, index=False)

    excel_reader = ExcelReader()

    result = excel_reader.read_excel(test_file)

    assert list(result.columns) == [
        "Employee Name",
        "Annual Salary"
    ]
