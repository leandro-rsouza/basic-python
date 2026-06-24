movieList = ["Titanic", "The Dark Knight", "Inception"]
rating = {
    "Titanic": [7, 8, 9],
    "The Dark Knight": [9, 8, 7.5],
    "Inception": [8, 9.5, 7],
}

average_rating = lambda movie_name: sum(rating[movie_name]) / len(rating[movie_name])
print(average_rating("Titanic"))