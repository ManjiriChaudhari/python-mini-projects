# 🛡️ RPG Character Builder in Python

A Python project that creates an **RPG (Role-Playing Game) character sheet** based on user-defined attributes. The program validates the character's name and stat allocation before generating a visual character profile.

## 📖 About the Project

This project simulates the character creation process found in RPG games. Users can assign points to three core attributes:

- 💪 **Strength (STR)**
- 🧠 **Intelligence (INT)**
- 🎭 **Charisma (CHA)**

The program validates all inputs and displays the character's stats using a simple visual representation.

## ✨ Features

- Create a custom RPG character.
- Validate the character name.
- Prevent spaces in character names.
- Limit character name length.
- Ensure all stats are integers.
- Validate minimum and maximum stat values.
- Require exactly **7 total stat points**.
- Display stats using filled (`●`) and empty (`○`) circles.

## 🛠️ Technologies Used

- Python 3

## 📂 Project Structure

```text id="7p3m9x"
rpg-character-builder/
├── rpg_character.py
└── README.md
```

## 💻 Source Code

```python id="4k8n2v"
def create_character(name, strength, intelligence, charisma):
    # Validate character name
    if not isinstance(name, str):
        return "The character name should be a string"

    if name == "":
        return "The character should have a name"

    if len(name) > 10:
        return "The character name is too long"

    if " " in name:
        return "The character name should not contain spaces"

    # Validate stats are integers
    if (not isinstance(strength, int) or
        not isinstance(intelligence, int) or
        not isinstance(charisma, int)):
        return "All stats should be integers"

    # Validate minimum stat value
    if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"

    # Validate maximum stat value
    if strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"

    # Validate total points
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    # Build the character sheet
    return (
        f"{name}\n"
        f"STR {'●' * strength}{'○' * (10 - strength)}\n"
        f"INT {'●' * intelligence}{'○' * (10 - intelligence)}\n"
        f"CHA {'●' * charisma}{'○' * (10 - charisma)}"
    )


print(create_character("ren", 4, 2, 1))
```

## 🚀 Example

### Input

```python id="2m5w8q"
print(create_character("ren", 4, 2, 1))
```

### Output

```text id="9v3j6k"
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○
```

## 📊 Validation Rules

| Input | Validation Rule |
|---|---|
| Name | Must be a string |
| Name | Cannot be empty |
| Name | Maximum 10 characters |
| Name | Cannot contain spaces |
| Stats | Must be integers |
| Stats | Each stat must be between 1 and 4 |
| Total Points | All three stats must add up to exactly 7 |

## 🧪 Sample Invalid Inputs

**1. Empty name**

```python id="3q7n1p"
create_character("", 4, 2, 1)
```

Output:

```text id="6w2k9m"
The character should have a name
```

**2. Name contains spaces**

```python id="8r4v2x"
create_character("Dark Knight", 4, 2, 1)
```

Output:

```text id="1j5p7n"
The character name should not contain spaces
```

**3. Invalid stat distribution**

```python id="5m9q3k"
create_character("ren", 4, 4, 4)
```

Output:

```text id="7x2v6w"
The character should start with 7 points
```

**4. Stat out of range**

```python id="4n8j2p"
create_character("ren", 5, 1, 1)
```

Output:

```text id="9k3m5v"
All stats should be no more than 4
```

## 📈 Complexity Analysis

| Metric | Complexity |
|---|---|
| Time Complexity | O(1) |
| Space Complexity | O(1) |

## 🎯 Learning Outcomes

This project demonstrates:

- Python functions.
- Input validation.
- Conditional statements.
- String formatting with f-strings.
- String multiplication.
- Logical operators.
- Basic game character modeling.

## 🚀 Future Improvements

- Allow users to create characters using `input()`.
- Add additional attributes such as Health, Agility, and Luck.
- Introduce character classes such as Warrior, Mage, and Rogue.
- Save characters to a file.
- Generate random characters.
- Build a GUI using Tkinter.
- Create a web-based RPG character creator using Flask.

## 🚀 How to Run

1. Clone the consolidated repository:

```bash id="2p6v8n"
git clone https://github.com/ManjiriChaudhari/python-mini-projects.git
```

2. Navigate to the repository:

```bash id="8m4q1j"
cd python-mini-projects
```

3. Run the program:

```bash id="5w9k3r"
python projects/04_object_oriented_programming/rpg-character-builder/rpg_character.py
```

If `python` doesn't work on your system, try `python3`.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ If you find this project useful, consider starring the repository. Contributions, suggestions, and feedback are welcome!
