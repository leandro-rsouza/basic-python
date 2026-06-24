import flet as ft

def main(page: ft.Page):

    style = ft.TextStyle(
        color=ft.Colors.PINK_900,
        weight=ft.FontWeight.BOLD,
        size=16,
    )

    def add(e):
        filmList.append(addList.value)
        movieList.controls.append(
            ft.Text(
                value=addList.value,
                style=style
            )
        )
        addList.value = ""
        page.update()

    filmList = ["The Dark Knight", "Justice League", "Pulp Fiction", "Independence Day"]
    
    movieList = ft.ListView()

    addList = ft.TextField(
        hint_text="Adicione um filme...",
        capitalization=ft.TextCapitalization.WORDS,
        on_submit=add,
    )

    for movie in filmList:
        movieList.controls.append(
            ft.Text(
                value=movie,
                style=style
            )
        )
    page.add(addList, movieList)

ft.app(target=main)