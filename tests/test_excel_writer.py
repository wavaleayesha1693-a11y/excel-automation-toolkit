import pandas as pd
import pytest

from src.modules.excel_writer import ExcelWriter
from src.exceptions.exceptions import OutputError


def test_write_to_excel(tmp_path):
    """
    Test that a DataFrame is successfully written to Excel.
    """

    output_path = tmp_path / "output" / "result.xlsx"

    dataframe = pd.DataFrame({
        "Name": ["Alice", "Bob"],
        "Salary": [50000, 60000]
    })

    writer = ExcelWriter()

    writer.write_to_excel(
        dataframe,
        output_path
    )

    assert output_path.exists()

    result = pd.read_excel(output_path)

    assert result.shape == (2, 2)
    assert result["Name"].tolist() == ["Alice", "Bob"]
    assert result["Salary"].tolist() == [50000, 60000]


def test_output_directory_created(tmp_path):
    """
    Test that the output directory is created automatically.
    """

    output_path = (
        tmp_path
        / "new_output"
        / "nested"
        / "result.xlsx"
    )

    dataframe = pd.DataFrame({
        "Name": ["Alice"]
    })

    writer = ExcelWriter()

    writer.write_to_excel(
        dataframe,
        output_path
    )

    assert output_path.exists()
    assert output_path.parent.exists()


def test_existing_output_file_raises_error(tmp_path):
    """
    Test that an existing output file is not overwritten.
    """

    output_path = tmp_path / "result.xlsx"

    dataframe = pd.DataFrame({
        "Name": ["Alice"]
    })

    # Create the file first
    dataframe.to_excel(
        output_path,
        index=False
    )

    writer = ExcelWriter()

    with pytest.raises(FileExistsError):
        writer.write_to_excel(
            dataframe,
            output_path
        )

def test_write_to_excel_raises_error_if_file_exists(tmp_path):
    dataframe = pd.DataFrame(
        {
            "Name": ["Ayesha"],
            "Salary": [50000]
        }
    )

    output_file = tmp_path / "output.xlsx"
    output_file.touch()

    writer = ExcelWriter()

    with pytest.raises(
        FileExistsError,
        match="Output file already exists"
    ):
        writer.write_to_excel(
            dataframe,
            output_file
        )


def test_write_to_excel_handles_write_failure(
    tmp_path,
    monkeypatch
):
    dataframe = pd.DataFrame(
        {
            "Name": ["Ayesha"],
            "Salary": [50000]
        }
    )

    output_file = tmp_path / "output.xlsx"

    writer = ExcelWriter()

    def mock_to_excel(*args, **kwargs):
        raise PermissionError("Permission denied")

    monkeypatch.setattr(
        pd.DataFrame,
        "to_excel",
        mock_to_excel
    )

    with pytest.raises(
        OutputError,
        match="Failed to write Excel output: Permission denied"
    ):
        writer.write_to_excel(
            dataframe,
            output_file
        )


def test_write_to_excel_creates_missing_output_directory(
    tmp_path
):
    dataframe = pd.DataFrame(
        {
            "Name": ["Ayesha"],
            "Salary": [50000]
        }
    )

    output_file = (
        tmp_path
        / "new_folder"
        / "output.xlsx"
    )

    writer = ExcelWriter()

    writer.write_to_excel(
        dataframe,
        output_file
    )

    assert output_file.exists()        


def test_write_empty_dataframe(tmp_path):
    """Test that an empty DataFrame can be written to Excel."""

    dataframe = pd.DataFrame()

    output_file = tmp_path / "empty.xlsx"

    writer = ExcelWriter()

    writer.write_to_excel(dataframe, output_file)

    assert output_file.exists()

    result = pd.read_excel(output_file)

    assert result.empty


def test_write_numeric_only_dataframe(tmp_path):
    """Test writing a DataFrame containing only numeric columns."""

    dataframe = pd.DataFrame({
        "Employee_ID": [101, 102],
        "Salary": [50000, 60000]
    })

    output_file = tmp_path / "numeric.xlsx"

    writer = ExcelWriter()

    writer.write_to_excel(dataframe, output_file)

    result = pd.read_excel(output_file)

    pd.testing.assert_frame_equal(result, dataframe)
