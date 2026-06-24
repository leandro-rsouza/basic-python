import flet as ft

def main(page: ft.Page):
    movieList = ["Jurassic World", "Inception", "The Dark Knight", "Independence Day"]

    def search(e):
        movieName = searchName.value

        foundMovies = [movie for movie in movieList if movieName.lower() in movie.lower()]

        if foundMovies:
            showMovie.controls.clear()
            for foundMovie in foundMovies:
                showMovie.controls.append(
                    ft.Text(value=foundMovie)
                )
                showMovie.update()


    searchName = ft.TextField(
        hint_text="Digite o nome do filme...",
        on_submit=search
    )

    showMovie = ft.ListView()

    page.add(
        searchName,
        showMovie,
    )

ft.app(target=main)