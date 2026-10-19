"""
Configuration settings for the Excel Automation Toolkit.
"""

REQUIRED_COLUMNS = [
    "Employee_ID",
    "Name",
    "Salary"
]


COLUMN_MAPPING = {
    "Employee_ID": "Emp_ID",
    "Name": "Employee_Name",
    "Salary": "Annual_Salary",
    "Department_Name": "Dept_Name"
}


DTYPE_MAPPING = {
    "Emp_ID": "int",
    "Annual_Salary": "float",
    "Department": "string"
}


TEXT_CASE = "lower"