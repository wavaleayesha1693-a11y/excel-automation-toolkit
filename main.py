import argparse
import logging
from pathlib import Path
from src.exceptions.exceptions import ExcelAutomationError

from src.config.config import (
    REQUIRED_COLUMNS,
    COLUMN_MAPPING,
    DTYPE_MAPPING,
    TEXT_CASE
)

from src.modules.file_handler import FileHandler
from src.modules.excel_reader import ExcelReader
from src.modules.data_validator import DataValidator
from src.modules.data_cleaner import DataCleaner
from src.modules.data_transformer import DataTransformer
from src.modules.excel_writer import ExcelWriter


# --------------------------------------------------
# Configure logging
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)


def parse_arguments(args=None):
    """
    Parse command-line arguments.

    Args:
        args (list, optional):
            Command-line arguments to parse.
            If None, arguments are taken from sys.argv.

    Returns:
        argparse.Namespace:
            Parsed command-line arguments.
    """

    parser = argparse.ArgumentParser(
        description="Excel Automation Toolkit"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input Excel file."
    )

    parser.add_argument(
        "--output",
        default=None,
        help="Path to the output Excel file."
    )

    return parser.parse_args(args)


def main():
    """
    Main entry point for the Excel Automation Toolkit.
    """

    # --------------------------------------------------
    # 1. Parse CLI arguments
    # --------------------------------------------------

    args = parse_arguments()

    input_path = Path(args.input)

    # --------------------------------------------------
    # 2. Determine output path
    # --------------------------------------------------

    if args.output:
        output_path = Path(args.output)
    else:
        output_path = (
            input_path.parent
            / f"{input_path.stem}_cleaned{input_path.suffix}"
        )

    # --------------------------------------------------
    # 3. Initialize modules
    # --------------------------------------------------

    file_handler = FileHandler()
    excel_reader = ExcelReader()
    data_validator = DataValidator()
    data_cleaner = DataCleaner()
    data_transformer = DataTransformer()
    excel_writer = ExcelWriter()

    # --------------------------------------------------
    # 4. Validate input file
    # --------------------------------------------------

    file_handler.validate_file_exists(input_path)
    file_handler.validate_file_extension(input_path)

    # --------------------------------------------------
    # 5. Read Excel
    # --------------------------------------------------

    dataframe = excel_reader.read_excel(input_path)

    # --------------------------------------------------
    # 6. Validate dataframe
    # --------------------------------------------------

    data_validator.validate_dataframe(
    dataframe
    )

   # --------------------------------------------------
   # 7. Validate required columns
   # --------------------------------------------------
  
    data_validator.validate_required_columns(
        dataframe,
        REQUIRED_COLUMNS
        )
    
    # --------------------------------------------------
    # 8. Remove duplicate rows
    # --------------------------------------------------

    cleaned_dataframe = data_cleaner.remove_duplicate_rows(
        dataframe
    )

    # --------------------------------------------------
    # 9. Generate missing-value report
    # --------------------------------------------------

    missing_value_report = (
        data_cleaner.get_missing_value_report(
            cleaned_dataframe
        )
    )

    # --------------------------------------------------
    # 10. Fill missing values
    # --------------------------------------------------

    cleaned_dataframe = data_cleaner.fill_missing_values(
        cleaned_dataframe
    )

    # --------------------------------------------------
    # 11. Transform DataFrame
    # --------------------------------------------------

    transformed_dataframe = data_transformer.transform(
        cleaned_dataframe,
        case=TEXT_CASE,
        column_mapping=COLUMN_MAPPING,
        dtype_mapping=DTYPE_MAPPING
    )

    # --------------------------------------------------
    # 12. Write cleaned Excel
    # --------------------------------------------------

    excel_writer.write_to_excel(
        transformed_dataframe,
        output_path
    )

    # --------------------------------------------------
    # 13. Display completion message
    # --------------------------------------------------

    print("\nDataFrame transformation completed successfully!")
    print(f"Cleaned file saved to: {output_path}")


if __name__ == "__main__":
    try:
        main()
    except ExcelAutomationError as error:
        logging.error("%s", error)