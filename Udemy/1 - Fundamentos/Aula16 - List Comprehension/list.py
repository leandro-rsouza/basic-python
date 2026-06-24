numbers = [i for i in range(0,5)]
print(numbers)

movieList = ["Jurassic World", "Inception", "The Dark Knight", "Independence Day"]

# Procurando filmes com a letra "E"
movieSearch = [movie for movie in movieList if 'e' in movie.lower()]
print(movieSearch)
    