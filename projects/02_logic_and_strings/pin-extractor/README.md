# 🔐 PIN Extractor in Python

A Python program that extracts hidden PIN codes from poems using a unique word-length pattern. Each poem is analyzed line by line, and the resulting sequence of numbers forms a secret PIN.

## 📌 Overview

The `pin_extractor()` function processes a list of poems and generates a PIN for each poem using the following rules:

1. Split each poem into individual lines.
2. For each line, select the word whose position matches the current line index, starting from zero.
3. Append the length of the selected word to the PIN.
4. If the line does not contain enough words, append `0`.
5. Return a list containing the generated PIN for every poem.

## 🚀 Features

- Processes multiple poems at once.
- Generates numeric PINs based on word lengths.
- Handles missing words by inserting `0`.
- Uses a beginner-friendly Python implementation.

## 🛠️ Technologies Used

- Python 3
- String methods
- Lists
- Loops
- Functions
- `enumerate()`

## 📂 Project Structure

```text
pin-extractor/
├── extractor.py
└── README.md
```

## 💻 Code

```python
def pin_extractor(poems):
    secret_codes = []

    for poem in poems:
        secret_code = ''
        lines = poem.split('\n')

        for line_index, line in enumerate(lines):
            words = line.split()

            if len(words) > line_index:
                secret_code += str(len(words[line_index]))
            else:
                secret_code += '0'

        secret_codes.append(secret_code)

    return secret_codes


poem = """Stars and the moon
shine in the sky
white and
until the end of the night"""

poem2 = """The grass is green
here and there
hoping for rain
before it turns yellow"""

poem3 = """There
once
was
a
dragon"""

print(pin_extractor([poem, poem2, poem3]))
```

## ▶️ Example Output

```text
['5345', '4356', '50000']
```

## 🧠 How It Works

Consider the first poem:

```text
Stars and the moon
shine in the sky
white and
until the end of the night
```

| Line Index | Selected Word | Word Length |
|---|---|---:|
| 0 | Stars | 5 |
| 1 | in | 2 |
| 2 | No third word available | 0 |
| 3 | the | 3 |

The resulting PIN for this poem is `5203`.

The program uses zero-based indexing, meaning the first line selects the first word, the second line selects the second word, and so on.

## 📖 Concepts Practiced

- Defining functions.
- Nested loops.
- String manipulation.
- List operations.
- Conditional statements.
- Indexing.
- `enumerate()`.
- Algorithmic thinking.

## 🎯 Learning Outcomes

This project demonstrates how text can be processed programmatically to extract hidden patterns. It helps develop an understanding of:

- Text parsing.
- Working with lists of strings.
- Conditional logic.
- Building simple encoding algorithms.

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
python projects/02_logic_and_strings/pin-extractor/extractor.py
```

If `python` doesn't work on your system, try `python3`.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ If you find this project helpful, consider starring the repository!
