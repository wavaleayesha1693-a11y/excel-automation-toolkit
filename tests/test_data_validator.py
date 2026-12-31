import pandas as pd
import pytest

from src.modules.data_validator import DataValidator
from src.exceptions.exceptions import DataValidationError


def test_validate_dataframe_with_valid_dataframe():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ayesha", "John"],
            "Amount": [100, 200]
        }
    )

    validator = DataValidator()

    assert validator.validate_dataframe(dataframe) is True


def test_validate_dataframe_with_empty_dataframe():
    dataframe = pd.DataFrame()

    validator = DataValidator()

    with pytest.raises(DataValidationError,match="Input DataFrame cannot be empty"):
        validator.validate_dataframe(dataframe)


def test_validate_dataframe_with_invalid_input():
    validator = DataValidator()

    with pytest.raises(
        DataValidationError,
        match="Input must be a pandas DataFrame"
    ):
        validator.validate_dataframe(None)


def test_validate_required_columns_success():
    dataframe = pd.DataFrame(
        {
            "Customer_ID": [1, 2],
            "Customer_Name": ["Ayesha", "John"],
            "Amount": [100, 200]
        }
    )

    required_columns = [
        "Customer_ID",
        "Customer_Name",
        "Amount"
    ]

    validator = DataValidator()

    assert validator.validate_required_columns(
        dataframe,
        required_columns
    ) is True


def test_validate_required_columns_missing_column():
    dataframe = pd.DataFrame(
        {
            "Customer_ID": [1, 2],
            "Customer_Name": ["Ayesha", "John"]
        }
    )

    required_columns = [
        "Customer_ID",
        "Customer_Name",
        "Amount"
    ]

    validator = DataValidator()

    with pytest.raises(
        DataValidationError,
        match="Missing required columns"
    ):
        validator.validate_required_columns(
            dataframe,
            required_columns
        )


def test_validate_required_columns_multiple_missing_columns():
    dataframe = pd.DataFrame(
        {
            "Customer_ID": [1, 2]
        }
    )

    required_columns = [
        "Customer_ID",
        "Customer_Name",
        "Amount",
        "Date"
    ]

    validator = DataValidator()

    with pytest.raises(
        DataValidationError,
        match="Missing required columns"
    ):
        validator.validate_required_columns(
            dataframe,
            required_columns
        )


def test_validate_dataframe_with_columns_but_no_rows():
    """Test that a DataFrame with headers but no rows is rejected."""

    dataframe = pd.DataFrame(columns=["Name", "Amount"])

    validator = DataValidator()

    with pytest.raises(
        DataValidationError,
        match="Input DataFrame cannot be empty"
    ):
        validator.validate_dataframe(dataframe)


def test_validate_required_columns_empty_list():
    """Test validation when no required columns are specified."""

    dataframe = pd.DataFrame({
        "Name": ["Ayesha"],
        "Amount": [100]
    })

    validator = DataValidator()

    assert validator.validate_required_columns(
        dataframe,
        []
    ) is True


def test_validate_required_columns_all_missing():
    """Test when none of the required columns exist."""

    dataframe = pd.DataFrame({
        "Name": ["Ayesha"]
    })

    validator = DataValidator()

    with pytest.raises(
        DataValidationError,
        match="Missing required columns"
    ):
        validator.validate_required_columns(
            dataframe,
            ["Employee_ID", "Salary", "Department"]
        )
