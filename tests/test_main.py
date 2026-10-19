import pytest

from main import parse_arguments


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