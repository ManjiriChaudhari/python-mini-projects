# 🔢 Number Pattern Generator in Python

A beginner-friendly Python program that generates a sequence of numbers from **1 to n**, separated by spaces. It also validates input to ensure that the given value is a positive integer.

## 📌 Features

- Accepts an integer as input.
- Validates that the input is an integer.
- Ensures the input is greater than zero.
- Generates a number pattern from **1 to n**.
- Returns descriptive error messages for invalid inputs.

## 🛠️ Technologies Used

- Python 3

## 📂 Project Structure

```text
number-pattern-generator/
├── generator.py
└── README.md
```

## 💻 Code

```python
def number_pattern(n):
    if not isinstance(n, int):
        return "Argument must be an integer value."

    if n < 1:
        return "Argument must be an integer greater than 0."

    pattern = ""

    for i in range(1, n + 1):
        pattern += str(i)
        if i != n:
            pattern += " "

    return pattern


print(number_pattern(4))
```

## ▶️ Example Output

```text
1 2 3 4
```

## 🧪 Test Cases

| Input | Expected Output |
|---|---|
| `number_pattern(4)` | `1 2 3 4` |
| `number_pattern(1)` | `1` |
| `number_pattern(7)` | `1 2 3 4 5 6 7` |
| `number_pattern(0)` | `Argument must be an integer greater than 0.` |
| `number_pattern(-3)` | `Argument must be an integer greater than 0.` |
| `number_pattern("5")` | `Argument must be an integer value.` |
| `number_pattern(3.5)` | `Argument must be an integer value.` |

## 📖 How It Works

1. Checks whether the input is an integer.
2. Verifies that the integer is greater than zero.
3. Uses a `for` loop to generate numbers from 1 to n.
4. Adds each number to the output string with spaces between them.
5. Returns the completed pattern.

## 🚀 How to Run

1. Clone the consolidated repository:

```bash
git clone https://github.com/ManjiriChaudhari/python-mini-projects.git
```

2. Navigate to the repository:

```bash
cd python-mini-projects
```

3. Run the program:

```bash
python projects/02_logic_and_strings/number-pattern-generator/generator.py
```

If `python` doesn't work on your system, try `python3`.

## 🎯 Learning Objectives

This project demonstrates:

- Python functions.
- Input validation.
- Conditional statements (`if`).
- `for` loops.
- String concatenation.
- Returning values from functions.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ Feel free to explore the project and learn along!


