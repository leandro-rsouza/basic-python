listMovie = ["Inception", "The Dark Knight", "Justice League", "John Weak"]

for films in listMovie:
    print(films)

for films in listMovie:
    if films == "The Dark Knight":
        break
    print(films)

for films in listMovie:
    if films == "The Dark Knight":
        continue
    print(films)