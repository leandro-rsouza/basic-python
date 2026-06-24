# Procurando filmes
movieList = ["Jurassic World", "Inception", "The Dark Knight", "Independence Day"]

while True:
    searchName = input("Digite o nome do filme ('sair' para encerrar): ")

    if searchName.lower() == 'sair':
        print("Encerrando...")
        break

    foundMovies = [movie for movie in movieList if searchName.lower() in movie.lower()]
    if foundMovies:
        print(f"Filme(s) encontrado(s): {searchName}")
        for foundMovie in foundMovies:
            print(foundMovie)
    else:
        print(f"Nenhum filme foi encontrado!")
