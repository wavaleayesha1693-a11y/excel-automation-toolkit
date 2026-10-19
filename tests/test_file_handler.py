import pytest

from src.modules.file_handler import FileHandler


def test_validate_file_exists(tmp_path):
    """
    Test that an existing file passes validation.
    """

    file_path = tmp_path / "test.xlsx"

    # Actually create the file
    file_path.write_text("test content")

    print(f"\nTEST FILE: {file_path}")
    print(f"FILE EXISTS: {file_path.exists()}")
    print(f"IS FILE: {file_path.is_file()}")

    file_handler = FileHandler()

    file_handler.validate_file_exists(file_path)


def test_validate_file_exists_missing_file(tmp_path):
    """
    Test that a missing file raises FileNotFoundError.
    """

    file_path = tmp_path / "missing.xlsx"

    file_handler = FileHandler()

    with pytest.raises(FileNotFoundError):
        file_handler.validate_file_exists(file_path)


def test_validate_file_exists_rejects_directory(tmp_path):
    """
    Test that a directory is rejected.
    """

    directory = tmp_path / "input_folder"
    directory.mkdir()

    file_handler = FileHandler()

    with pytest.raises(FileNotFoundError):
        file_handler.validate_file_exists(directory)