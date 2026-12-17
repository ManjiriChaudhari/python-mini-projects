# 💰 Discount Calculator

A Python project that calculates the final price of a product after applying a percentage discount. It includes input validation to ensure that only valid prices and discount percentages are accepted.

## 📌 Features
 
- Calculates the final price after applying a discount.
- Validates that the price is numeric.
- Validates that the discount is numeric.
- Ensures the price is greater than zero.
- Ensures the discount percentage is between 0% and 100%.
- Returns meaningful error messages for invalid inputs.

## 🛠️ Technologies Used

- Python 3

## 📂 Project Structure

```text
apply-discount-function/
├── discount_calculator.py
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

3. Run the project:

```bash
python projects/01_basic_calculators/apply-discount-function/discount_calculator.py
```

If `python` doesn't work on your system, try `python3`.

## 💻 Source Code

```python
def apply_discount(price, discount):
    if not isinstance(price, (int, float)):
        return "The price should be a number"

    if not isinstance(discount, (int, float)):
        return "The discount should be a number"

    if price <= 0:
        return "The price should be greater than 0"

    if discount < 0 or discount > 100:
        return "The discount should be between 0 and 100"

    discount_amount = price * (discount / 100)
    final_price = price - discount_amount

    return final_price


# Test Cases
print(apply_discount(1000, 20))
print(apply_discount(500, 10))
print(apply_discount(250, 100))
print(apply_discount("100", 20))
print(apply_discount(100, "20"))
print(apply_discount(-100, 20))
print(apply_discount(100, 120))
```

## 📸 Sample Output

```text
800.0
450.0
0.0
The price should be a number
The discount should be a number
The price should be greater than 0
The discount should be between 0 and 100
```

## 📊 Complexity Analysis

| Metric | Complexity |
|---|---|
| Time Complexity | O(1) |
| Space Complexity | O(1) |

Both complexities are constant because the function performs a fixed number of operations and uses a fixed amount of additional space.

## 🎯 Learning Objectives

- Understand Python functions.
- Apply conditional statements.
- Validate function arguments.
- Perform percentage calculations.
- Handle invalid inputs.
- Understand time and space complexity.

## 🚀 Future Improvements

- Accept user input using `input()`.
- Round the final price to two decimal places.
- Support discount coupons and promotional offers.
- Build a graphical user interface.
- Convert the project into a web application.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ Feel free to explore the project and learn along!
