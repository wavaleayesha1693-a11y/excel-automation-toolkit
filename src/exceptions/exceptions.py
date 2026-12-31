class ExcelAutomationError(Exception):
    """Base exception for the Excel Automation Toolkit."""


class FileValidationError(ExcelAutomationError):
    """Raised when input or file validation fails."""


class DataValidationError(ExcelAutomationError):
    """Raised when DataFrame validation fails."""


class TransformationError(ExcelAutomationError):
    """Raised when data transformation fails."""


class OutputError(ExcelAutomationError):
    """Raised when writing the output file fails."""