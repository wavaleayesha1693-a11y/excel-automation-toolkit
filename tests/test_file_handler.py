import pytest

from pathlib import Path
from src.modules.file_handler import FileHandler
from src.exceptions.exceptions import FileValidationError


def test_validate_file_exists(tmp_path):
    """
    Test that an existing file passes validation.
    """

    file_path = tmp_path / "test.xlsx"

    # Actually create the file
    file_path.write_text("test content")

    file_handler = FileHandler()

    assert file_handler.validate_file_exists(file_path) is True

def test_validate_file_exists_missing_file(tmp_path):
    """
    Test that a missing file raises FileNotFoundError.
    """

    file_path = tmp_path / "missing.xlsx"

    file_handler = FileHandler()

    with pytest.raises(FileValidationError):
        file_handler.validate_file_exists(file_path)


def test_validate_file_exists_rejects_directory(tmp_path):
    """
    Test that a directory is rejected.
    """

    directory = tmp_path / "input_folder"
    directory.mkdir()

    file_handler = FileHandler()

    with pytest.raises(FileValidationError):
        file_handler.validate_file_exists(directory)


def test_validate_file_extension():
    """Test that supported file extensions pass validation."""

    file_handler = FileHandler()

    assert file_handler.validate_file_extension(
        Path("employees.xlsx")
    ) is True


def test_validate_file_extension_uppercase():
    """Test that uppercase extensions are supported."""

    file_handler = FileHandler()

    assert file_handler.validate_file_extension(
        Path("employees.XLSX")
    ) is True


def test_validate_file_extension_unsupported():
    """Test that unsupported extensions raise an error."""

    file_handler = FileHandler()

    with pytest.raises(FileValidationError):
        file_handler.validate_file_extension(
            Path("employees.pdf")
        )
