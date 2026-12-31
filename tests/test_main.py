from pathlib import Path

import pytest
import pandas as pd
import argparse

from main import main, parse_arguments
from src.modules.excel_reader import ExcelReader
from src.modules.data_transformer import DataTransformer
from src.exceptions.exceptions import FileValidationError
from src.modules.file_handler import FileHandler


def test_input_argument():
    """
    Test that the --input argument is parsed correctly.
    """

    args = parse_arguments(
        ["--input", "Employee_Details.xlsx"]
    )

    assert args.input == "Employee_Details.xlsx"


def test_input_and_output_arguments():
    """
    Test that both --input and --output are parsed correctly.
    """

    args = parse_arguments(
        [
            "--input",
            "Employee_Details.xlsx",
            "--output",
            "cleaned.xlsx"
        ]
    )

    assert args.input == "Employee_Details.xlsx"
    assert args.output == "cleaned.xlsx"


def test_output_defaults_to_none():
    """
    Test that output is optional.
    """

    args = parse_arguments(
        ["--input", "Employee_Details.xlsx"]
    )

    assert args.output is None


def test_input_argument_is_required():
    """
    Test that --input is mandatory.
    """

    with pytest.raises(SystemExit):

        parse_arguments([])


def test_cli_accepts_custom_output_path():
    """
    Test that a custom output directory and filename
    are accepted.
    """

    args = parse_arguments(
        [
            "--input",
            "Employee_Details.xlsx",
            "--output",
            "output/final_result.xlsx"
        ]
    )

    assert args.output == "output/final_result.xlsx"


def test_main_handles_transformation_failure(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path
    ):
    input_file = tmp_path / "input.xlsx"
    input_file.touch()

    output_file = tmp_path / "output.xlsx"

    def mock_parse_arguments():
        return argparse.Namespace(
            input=str(input_file),
            output=str(output_file)
        )

    
    def mock_read_excel(self, file_path):
        return pd.DataFrame(
            {
                "Employee_ID": [1],
                "Name": ["Ayesha"],
                "Salary": [50000]
            }
        )

    def mock_transform(
        self,
        dataframe,
        case,
        column_mapping,
        dtype_mapping
    ):
        raise ValueError("Transformation failed")

    monkeypatch.setattr(
        "main.parse_arguments",
        mock_parse_arguments
    )

    monkeypatch.setattr(
        ExcelReader,
        "read_excel",
        mock_read_excel
    )

    monkeypatch.setattr(
        DataTransformer,
        "transform",
        mock_transform
    )

    with pytest.raises(
        ValueError,
        match="Transformation failed"
    ):
        main()
    
def test_main_handles_file_validation_error(
    monkeypatch: pytest.MonkeyPatch
):
    def mock_parse_arguments():
        return argparse.Namespace(
            input="missing.xlsx",
            output=None
        )

    def mock_validate_file_exists(self, file_path):
        raise FileValidationError("Input file not found.")

    monkeypatch.setattr(
        "main.parse_arguments",
        mock_parse_arguments
    )

    monkeypatch.setattr(
        FileHandler,
        "validate_file_exists",
        mock_validate_file_exists
    )

    with pytest.raises(
        FileValidationError,
        match="Input file not found."
    ):
        main()