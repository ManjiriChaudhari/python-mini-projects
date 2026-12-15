# 🌦️ Travel Weather Planner

A beginner-friendly Python project that determines whether a user can travel based on **distance**, **weather conditions**, and **available transportation** using conditional statements.

## 📌 Features

- 🚶 Allows walking for short distances if the weather is clear.
- 🚴 Recommends biking for medium distances when a bike is available.
- 🚗 Uses a car or ride-sharing service for long-distance travel.
- 🌧️ Prevents walking or biking during rainy weather.
- 🧠 Demonstrates nested `if`, `elif`, and `else` statements.

## 🛠️ Technologies Used

- Python 3

## 📂 Project Structure

```text id="4p7m2k"
travel-weather-planner/
├── travel_weather_planner.py
└── README.md
```

## ▶️ Code Logic

| Distance | Condition | Result |
|---|---|---|
| ≤ 1 mile | Not raining | Walk |
| ≤ 6 miles | Bike available and not raining | Bike |
| > 6 miles | Car or ride-share available | Travel |
| Otherwise | Transport unavailable or weather unsuitable | Do Not Travel |

## 💻 Example

```python id="8v2n5q"
distance_mi = 5
is_raining = False
has_bike = True
has_car = False
has_ride_share_app = False
```

### Output

```text id="3j6w9p"
True
```

**Explanation:** The destination is 5 miles away, it is not raining, and a bike is available, so traveling is possible.

## 📖 Concepts Covered

- Variables.
- Boolean values.
- Comparison operators.
- Logical operators (`and`, `or`, `not`).
- Conditional statements (`if`, `elif`, `else`).
- Nested conditions.
- Decision-making.

## 🚀 How to Run

1. Make sure Python 3 is installed.
2. Clone the consolidated repository:

```bash id="5k1m8v"
git clone https://github.com/ManjiriChaudhari/python-mini-projects.git
```

3. Navigate to the repository:

```bash id="9q4w2x"
cd python-mini-projects
```

4. Run the program:

```bash id="2n7p5m"
python projects/05_utility_applications/travel-weather-planner/travel_weather_planner.py
```

If `python` doesn't work on your system, try `python3`.

## 🌟 Future Enhancements

- Integrate a live Weather API.
- Add route and travel-time estimation.
- Support public transportation options.
- Create a GUI using Tkinter.
- Build a web version using Flask.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ If you find this project helpful, consider starring the repository!
