import flet as ft

def main(page: ft.Page):

    number = ft.Text(
        value=5+9
    )

    page.add(
        number
    )

ft.app(target=main)