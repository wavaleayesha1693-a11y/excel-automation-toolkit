import logging
from pathlib import Path
import pandas as pd

from src.exceptions.exceptions import OutputError

logger = logging.getLogger(__name__)


class ExcelWriter:
    """
    Handles writing DataFrames to Excel files
    for the Excel Automation Toolkit.
    """
    def __init__(self):
        """
        Initialize the ExcelWriter.
        """
        logger.info("ExcelWriter initialized successfully.")

    def write_to_excel(self,dataframe: pd.DataFrame,output_path: Path) -> None:
       """
        Write a DataFrame to an Excel file.

        Creates the output directory if it does not exist.
        Prevents accidental overwriting of an existing file.

        Args:
          dataframe (pd.DataFrame):
            DataFrame to write.

        output_path (Path):
            Path of the output Excel file.

        Raises:
         FileExistsError:
            If the output file already exists.

        Exception:
            If writing the DataFrame fails.
        
        """
       try:
        output_path = Path(output_path)

        # Create output directory if required
        if not output_path.parent.exists():
            output_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            logger.info(
                "Created output directory: %s",
                output_path.parent
            )

        # Prevent accidental overwrite
        if output_path.exists():
            logger.error(
                "Output file already exists: %s",
                output_path
            )

            raise FileExistsError(
                f"Output file already exists: {output_path}"
            )

        dataframe.to_excel(
            output_path,
            index=False
        )

        logger.info(
            "DataFrame written to Excel successfully: %s",
            output_path
        )

       except FileExistsError:
        raise

       except Exception as error:
        logger.error(
            "Failed to write DataFrame to Excel: %s",
            error
        )
        raise OutputError(
           f"Failed to write Excel output: {error}"
           ) from error

        