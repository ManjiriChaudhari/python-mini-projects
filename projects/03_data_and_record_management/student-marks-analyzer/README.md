# 🎓 Student Marks Analyzer

A Python project that analyzes a list of student marks. It validates the input, calculates key statistics, and displays useful insights such as the highest score, lowest score, average marks, and the number of students who passed or failed.

## 📌 Features

- Accepts a list of student marks.
- Validates that the input is a non-empty list.
- Ensures all marks are numeric values between 0 and 100.
- Finds the highest and lowest marks.
- Calculates the average score.
- Counts the number of passed and failed students.

## 🛠️ Technologies Used

- Python 3

## 📂 Project Structure

```text id="5p4k2m"
student-marks-analyzer/
├── analyzer.py
└── README.md
```

## ▶️ Example Output

```text id="7j3q1v"
{
 'Marks': [78, 45, 92, 33, 67, 89, 55],
 'Highest': 92,
 'Lowest': 33,
 'Average': 65.57,
 'Passed Students': 6,
 'Failed Students': 1
}
```

## 🧪 Test Cases

| Input | Expected Output |
|---|---|
| `[78, 45, 92, 33, 67]` | Highest: 92, Lowest: 33, Average: 63.0 |
| `[40, 50, 60]` | Passed Students: 3 |
| `[20, 30, 35]` | Failed Students: 3 |
| `[]` | `The list cannot be empty.` |
| `"marks"` | `Argument must be a list.` |
| `[85, "A", 75]` | `All marks must be numbers.` |
| `[90, 105]` | `Marks should be between 0 and 100.` |

## 📖 How It Works

1. Checks whether the input is a list.
2. Ensures the list is not empty.
3. Validates that every mark is numeric and between 0 and 100.
4. Calculates:
   - Highest mark.
   - Lowest mark.
   - Average mark.
5. Classifies students as:
   - **Passed:** Marks greater than or equal to 40.
   - **Failed:** Marks below 40.
6. Returns the analysis as a dictionary.

## 🚀 How to Run

1. Clone the consolidated repository:

```bash id="9k2m5w"
git clone https://github.com/ManjiriChaudhari/python-mini-projects.git
```

2. Navigate to the repository:

```bash id="3v6n8x"
cd python-mini-projects
```

3. Run the program:

```bash id="6h1r4t"
python projects/03_data_and_record_management/student-marks-analyzer/analyzer.py
```

If `python` doesn't work on your system, try `python3`.

## 🎯 Learning Objectives

This project demonstrates:

- Python lists.
- List iteration.
- List methods such as `append()`.
- Input validation.
- Conditional statements (`if`).
- Built-in functions (`sum()`, `max()`, `min()`, `len()`).
- Functions and return values.
- Dictionaries for structured output.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ If you find this project helpful, consider starring the repository!
