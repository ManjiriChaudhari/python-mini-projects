# Medical Data Validator

A Python-based medical data validation system designed to validate patient records, detect incorrect data types, identify invalid field values, and ensure consistent medical record formats.

## Overview

Medical records contain important patient information that must follow predefined data formats and validation rules.

This project uses Python to validate medical records and identify incorrect or missing information before the data can be processed further.

## Features

- **Patient ID Validation:** Checks patient IDs using Regular Expressions.
- **Age Validation:** Ensures age is an integer greater than or equal to 18.
- **Gender Validation:** Accepts male and female regardless of capitalization.
- **Diagnosis Validation:** Accepts string values or None.
- **Medication Validation:** Ensures medications are stored as a list of strings.
- **Visit ID Validation:** Validates visit IDs using Regular Expressions.
- **Structure Validation:** Checks required dictionary keys and data structures.
- **Error Reporting:** Identifies invalid fields and displays their record positions.

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- Dictionaries and Lists
- List Comprehensions
- Functions
- Data Type Checking
- Conditional Statements

## Project Structure

```text
medical-data-validator/
│
├── medical_data_validator.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/medical-data-validator.git
```

**2. Navigate to the project directory**

```bash
cd medical-data-validator
```

**3. Run the Python file**

```bash
python medical_data_validator.py
```

## Sample Validation Rules

| Field | Validation Rule |
|---|---|
| Patient ID | P followed by digits |
| Age | Integer, minimum 18 |
| Gender | Male or Female |
| Diagnosis | String or None |
| Medications | List containing strings |
| Last Visit ID | V followed by digits |

## Learning Outcomes

Through this project, I practised:

- Python data structures
- Regular expressions
- Data type validation
- List comprehensions
- Dictionary unpacking
- Logical operators
- Nested loops
- Error handling and validation logic

## Future Improvements

- Read medical records from CSV and JSON files.
- Generate validation reports.
- Add automated unit tests using Pytest.
- Build a REST API using FastAPI.
- Create a simple web interface for uploading and validating records.

## Author

**Manjiri Chaudhari**

Aspiring AI Engineer | Python | Machine Learning | Generative AI
