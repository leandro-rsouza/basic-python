films = {
    "Inception": {
        "yearLaunch": 2010,
        "imdbRating": 8.5,
        "genere": ["Sci-fi", "Adventure", "Thriller"]
    },
    "Justice League": {
        "yearLaunch": 2020,
        "imdbRating": 7.5,
        "genere": ["Sci-fi", "Adventure", "Action"]
    },
    "Guardians Of The Galaxy": {
        "yearLaunch": 2016,
        "imdbRating": 8.5,
        "genere": ["Sci-fi", "Adventure", "Action"]
    }
}

films["Guardians Of The Galaxy"]["director"] = "James Gun"

print(films.items())

for k, v in films.items():
    print('-'*50)
    print(f"{k}: \n{v}")
print('-'*50)
