# 🔐 Caesar Cipher in Python

A Python implementation of the **Caesar Cipher**, one of the oldest and simplest encryption techniques. This project allows users to encrypt and decrypt text using a specified shift value while preserving uppercase and lowercase letters.

## 📖 About the Project

The Caesar Cipher is a substitution cipher in which each letter in the plaintext is shifted a fixed number of positions through the alphabet.

For example, with a shift of 3:

- A → D
- B → E
- C → F

This project provides reusable functions for encryption and decryption, along with validation for the shift value.

> This project is intended for learning basic cryptography concepts, not for securing real-world sensitive information.

## ✨ Features

- Encrypt text using the Caesar Cipher.
- Decrypt encrypted text.
- Supports uppercase and lowercase letters.
- Preserves spaces, numbers, and special characters.
- Validates shift values.
- Uses reusable Python functions.

## 🛠️ Technologies Used

- Python 3

## 📂 Project Structure

```text
caesar-cipher/
├── caesar_cipher.py
└── README.md
```

## ▶️ How to Run

1. Clone the main repository:

```bash
git clone https://github.com/ManjiriChaudhari/python-mini-projects.git
```

2. Navigate to the repository:

```bash
cd python-mini-projects
```

3. Run the program:

```bash
python projects/02_logic_and_strings/caesar-cipher/caesar_cipher.py
```

If `python` doesn't work on your system, try `python3`.

## 💻 Source Code

```python
def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = -shift

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]

    translation_table = str.maketrans(
        alphabet + alphabet.upper(),
        shifted_alphabet + shifted_alphabet.upper()
    )

    encrypted_text = text.translate(translation_table)
    return encrypted_text


def encrypt(text, shift):
    return caesar(text, shift)


def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)


encrypted_text = encrypt("freeCodeCamp", 3)
print(encrypted_text)
```

## 🔍 Examples

### Encryption

```python
encrypted_text = encrypt("freeCodeCamp", 3)
print(encrypted_text)
```

Output:

```text
iuhhFrghFdps
```

### Decryption

```python
decrypted_text = decrypt("iuhhFrghFdps", 3)
print(decrypted_text)
```

Output:

```text
freeCodeCamp
```

## ⚙️ How It Works

1. Takes a text message and a shift value.
2. Validates that the shift is an integer between 1 and 25.
3. Creates a shifted version of the alphabet.
4. Uses `str.maketrans()` to create a translation table.
5. Encrypts or decrypts text depending on the selected mode.
6. Preserves uppercase letters and leaves numbers, spaces, and punctuation unchanged.

## 📊 Complexity Analysis

Let `n` represent the length of the input text.

| Metric | Complexity |
|---|---|
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## 🎯 Learning Outcomes

This project demonstrates:

- Python functions and reusable code.
- String manipulation.
- Conditional statements.
- Input validation.
- `str.maketrans()` and `translate()`.
- Basic cryptography concepts.
- Time and space complexity.

## 🚀 Future Improvements

- Accept user input using `input()`.
- Support custom alphabets.
- Add file encryption and decryption.
- Build a graphical user interface.
- Create a web version using Flask.
- Add a menu-driven interface.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ Feel free to explore the project and learn along!
