filmsList = ["The Dark Knight", "Justice League", "Pulp Fiction", "Independence Day"]
filmsCopy = filmsList.copy()

print(filmsList)
print("Posição de Justice League:", filmsList.index("Justice League"))

filmsList.append("Django Uncharted")
filmsList.remove("Justice League")
filmsList.insert(2, "Inglorius Bastards")

filmsList.sort(reverse=True)
print(filmsList)

print(filmsCopy)
filmsCopy.clear()
print("Lista Vazia:", filmsCopy)