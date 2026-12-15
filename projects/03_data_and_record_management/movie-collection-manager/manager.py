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
