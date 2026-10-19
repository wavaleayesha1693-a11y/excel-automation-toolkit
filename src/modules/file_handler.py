from pathlib import Path
import logging

logger = logging.getLogger(__name__)

SUPPORTED_EXTENSIONS = {
    ".xlsx",
    ".xls",
    ".csv"
}

class FileHandler:
    """
    Handles all file-related operations for the Excel Automation Toolkit.
    """

    def __init__(self):
        """
        Initialize the FileHandler.
        """
        logger.info("FileHandler initialized successfully.")


    def validate_file_exists(self, file_path: Path) -> None:
        """
         Validate that the provided path exists and is a file.

        Args:
         file_path (Path):
            Path to validate.

        Raises:
          FileNotFoundError:
            If the path does not exist or is not a file.
        """
        try:
            if not file_path.exists():
                logger.error(
                "File not found: %s",
                file_path
                )
                raise FileNotFoundError(
                f"File not found: {file_path}"
                )
        
            if not file_path.is_file():
                logger.error(
                "Path is not a file: %s",
                file_path
                )
                raise FileNotFoundError(
                    f"Path is not a file: {file_path}"
                )
        
            logger.info(
                "File exists and is valid: %s",
                file_path
                )
            return True
        
        except FileNotFoundError:
            raise
        
        except Exception as error:
            logger.error(
                "Failed to validate file: %s",
                error
            )
            raise

    def validate_file_extension(self, file_path: Path) -> bool:
        """
        Validate that the file has a supported extension.

        Args:
            file_path (Path): Path to the file.

        Returns:
            bool: True if the extension is supported.

        Raises:
            ValueError: If the file extension is not supported.
        """

        extension = file_path.suffix.lower()

        if extension not in SUPPORTED_EXTENSIONS:
            logger.error(
                "Unsupported file extension '%s' for file '%s'. Supported extensions: %s",
                extension,
                file_path,
                ", ".join(sorted(SUPPORTED_EXTENSIONS))
            )

            raise ValueError(
                f"Unsupported file extension '{extension}'. "
                f"Supported extensions: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
            )

        logger.info("File extension validated successfully: %s", file_path)
        return True