# Debug an ISBN Validator

## Description
A Python program that validates ISBN-10 and ISBN-13 codes using check-digit calculations and exception handling.

## Concepts Practiced
- Python functions
- String slicing and methods
- Lists and loops
- Exception handling (`try-except`)
- ValueError handling
- Input validation
- Conditional statements

## Features
- Validates ISBN-10 and ISBN-13 codes.
- Calculates and checks ISBN check digits.
- Handles invalid characters and incorrect input.
- Prevents program crashes using exception handling.
- Supports the ISBN-10 check digit `X`.

## Sample Inputs

| Input | Expected Output |
|---|---|
| `1530051126,10` | Valid ISBN Code. |
| `9781530051120,13` | Valid ISBN Code. |
| `1530051125,10` | Invalid ISBN Code. |
| `1530051125,A` | Length must be a number. |

## How to Run

```bash
python debug_isbn_validator.py
```

Uncomment `main()` at the bottom of the file to run the program independently.

## Learning Outcome
Practiced debugging Python code, handling exceptions, validating user input, and implementing ISBN check-digit algorithms.
