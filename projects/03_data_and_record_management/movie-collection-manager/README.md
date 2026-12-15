# 🎬 Movie Collection Manager

A beginner-friendly Python application that helps users manage their favorite movies. The program allows users to add, search, remove, and display movies using Python lists.

## 📌 Features

- Add movies to a collection.
- Remove movies from the collection.
- Search for a movie.
- Display all movies.
- Count the total number of movies.
- Validate the movie collection and requested actions.

## 🛠️ Technologies Used

- Python 3

## 📂 Project Structure

```text id="3m7q2p"
movie-collection-manager/
├── manager.py
└── README.md
```

## 💻 Code

```python id="8n2k5v"
def movie_manager(movies, action, movie=None):
    if not isinstance(movies, list):
        return "Movie collection must be a list."

    if action == "add":
        if movie:
            movies.append(movie)
            return movies
        return "Movie name is required."

    elif action == "remove":
        if movie in movies:
            movies.remove(movie)
            return movies
        return "Movie not found."

    elif action == "search":
        return movie in movies

    elif action == "display":
        return movies

    elif action == "count":
        return len(movies)

    else:
        return "Invalid action."


movie_list = ["Inception", "Interstellar", "Avatar"]

print(movie_manager(movie_list, "add", "Titanic"))
print(movie_manager(movie_list, "search", "Avatar"))
print(movie_manager(movie_list, "count"))
print(movie_manager(movie_list, "display"))
```

## ▶️ Example Output

```text id="5v1j9x"
['Inception', 'Interstellar', 'Avatar', 'Titanic']
True
4
['Inception', 'Interstellar', 'Avatar', 'Titanic']
```

## 🧪 Test Cases

| Operation | Expected Result |
|---|---|
| Add `"Titanic"` | Movie added to the collection |
| Remove `"Avatar"` | Movie removed from the collection |
| Search `"Inception"` | `True` |
| Search `"Jawan"` | `False` |
| Display | Complete movie list |
| Count | Total number of movies |
| Invalid action | `Invalid action.` |

## 📖 How It Works

1. Creates a list containing movie names.
2. Accepts an action to determine which operation to perform.
3. Uses Python list methods such as `append()` and `remove()`.
4. Uses the membership operator `in` to search for movies.
5. Returns the updated movie collection or the requested result.

## 🚀 How to Run

1. Clone the consolidated repository:

```bash id="4q6h2w"
git clone https://github.com/ManjiriChaudhari/python-mini-projects.git
```

2. Navigate to the repository:

```bash id="7p3n5k"
cd python-mini-projects
```

3. Run the program:

```bash id="2w8m4r"
python projects/03_data_and_record_management/movie-collection-manager/manager.py
```

If `python` doesn't work on your system, try `python3`.

## 🎯 Learning Objectives

This project demonstrates:

- Python lists.
- List methods (`append()`, `remove()`).
- Membership operator (`in`).
- Conditional statements.
- Functions.
- Input validation.
- CRUD-style operations.

## 👩‍💻 Author

**Manjiri Chaudhari**

GitHub: [ManjiriChaudhari](https://github.com/ManjiriChaudhari)

---

⭐ If you find this project helpful, consider starring the repository!
