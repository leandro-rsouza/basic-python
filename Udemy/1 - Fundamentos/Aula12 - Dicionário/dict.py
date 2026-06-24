film = {
    "title": "Inception",
    "yearLaunch": 2010,
    "imdbRating": 8.5,
    "genere": ["Sci-fi", "Adventure", "Action"]
}
print("-"*160)

print(film["genere"][0])
print(film.get("yearLaunch"))
print(film.keys())
print(film.values())
print(film.items())

print("-"*160)

for k,v in film.items():
    print(f"{k}: {v}")

print("-"*160)

for v in film.values():
    print(f"{v}")

print("-"*160)

film["director"] = "Christofer Nolan"
film.update({"imdbRating": 8.1})
print(film.items())
print("-"*160)
