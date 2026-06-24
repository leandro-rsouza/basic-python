import flet as ft

def main(page: ft.Page):

    page.add(
        ft.ListView(
            controls=[
                ft.Text(i) for i in range(10)
            ]
        )
    )

ft.app(target=main)
