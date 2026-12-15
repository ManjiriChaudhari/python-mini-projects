# 🎬 Movie Ticket Booking Calculator

A beginner-friendly Python project that simulates movie ticket booking conditions using conditional statements. The program checks ticket eligibility, applies membership discounts, calculates additional charges, and determines service charges based on seat type.

## 📌 Features

- Checks whether a user is eligible to book a movie ticket.
- Verifies eligibility for evening shows.
- Applies membership discounts when applicable.
- Adds extra charges for weekend and evening shows.
- Calculates service charges based on seat type.
- Uses conditional logic to determine booking conditions.

## 🛠️ Technologies Used

- Python 3

## 📂 Project Structure

```text id="x8s1k2"
movie-ticket-booking-calculator/
├── movie_ticket_booking.py
└── README.md
```

## ⚙️ Example Inputs

The program demonstrates the following booking conditions:

| Input | Example Value |
|---|---|
| Base Ticket Price | $15 |
| Age | 21 |
| Seat Type | Gold |
| Show Time | Evening |
| Membership Status | False |
| Weekend Booking | False |

## 📖 Business Logic

### 1. Booking Eligibility
- Users above 17 years can book tickets.
- Users aged 21 or above can book evening shows.

### 2. Membership Discount
- Members aged 21 or above receive a $3 discount.

### 3. Extra Charges
- An additional $2 charge is applied for evening shows or weekend bookings, according to the program's conditions.

### 4. Service Charges

| Seat Type | Service Charge |
|---|---:|
| Premium | $5 |
| Gold | $3 |
| Standard | $1 |

## ▶️ Sample Output

```text id="w1f4x6"
User is eligible to book a ticket
User is eligible for Evening shows
User does not qualify for membership discount
Discount: 0
Extra charges will be applied
Extra charges: 2
Ticket booking condition satisfied
Service charges: 3
```

## ▶️ How to Run

1. Clone the main repository:

```bash id="h7j2p9"
git clone https://github.com/ManjiriChaudhari/python-mini-projects.git
```

2. Navigate to the repository:

```bash id="b4m8q2"
cd python-mini-projects
```

3. Run the project:

```bash id="k5v3r1"
python projects/01_basic_calculators/movie-ticket-booking-calculator/movie_ticket_booking.py
```

Make sure Python 3 is installed on your system.

## 🎯 Learning Objectives

- Understand conditional statements (`if`, `elif`, `else`).
- Practise Boolean operators (`and`, `or`).
- Use comparison operators.
- Work with variables and Boolean values.
- Implement decision-making logic.
- Apply conditions to a practical booking scenario.

## 🚀 Future Improvements

- Accept user input using `input()`.
- Calculate the final payable amount.
- Support multiple ticket bookings.
- Add different movie categories.
- Generate booking receipts.
- Build a graphical interface using Tkinter.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ Feel free to explore the project and learn along!
