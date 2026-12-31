import logging
import pandas as pd

from src.exceptions.exceptions import DataValidationError

logger = logging.getLogger(__name__)

class DataValidator:
    """
    Validates data in DataFrames for the Excel Automation Toolkit.
    """

    def __init__(self):
        """
        Initialize the Data Validator.
        """
        logger.info("Data Validator initialized successfully.")


    def validate_dataframe(self, dataframe: pd.DataFrame) -> bool:
        """
        Validate that the input is a non-empty pandas DataFrame.

        Args:
            dataframe (pd.DataFrame):
                DataFrame to validate.

        Returns:
            bool:
                True if the DataFrame is valid.

        Raises:
            DataValidationError:
                If the input is not a pandas DataFrame.
                If the DataFrame is empty.
        """

        if not isinstance(dataframe, pd.DataFrame):
            logger.error("Input is not a pandas DataFrame.")
            raise DataValidationError(
                "Input must be a pandas DataFrame."
            )

        if dataframe.empty:
            logger.error("Input DataFrame is empty.")
            raise DataValidationError(
                "Input DataFrame cannot be empty."
            )

        logger.info(
            "DataFrame validation successful. Rows: %s, Columns: %s",
            len(dataframe),
            len(dataframe.columns)
        )

        return True    


    def validate_required_columns(self,dataframe: pd.DataFrame,required_columns: list[str]) -> bool:
        """
          Validate that all required columns are present.

        Args:
          dataframe (pd.DataFrame):
          DataFrame to validate.

        required_columns (list[str]):
            List of columns required for processing.

        Returns:
          bool:
            True if all required columns are present.

        Raises:
          ValueError:
            If one or more required columns are missing.
     """
        missing_columns = [
            column
            for column in required_columns
            if column not in dataframe.columns
            ]
        
        if missing_columns:
            logger.error(
                "Missing required columns: %s",
                missing_columns
                )
            raise DataValidationError(
                f"Missing required columns: {missing_columns}"
            )
    
        logger.info(
        "All required columns are present."
                )

        return True