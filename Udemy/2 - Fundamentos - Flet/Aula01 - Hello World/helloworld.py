import flet as ft

def main(page: ft.Page):

    page.add(
        ft.Text(
            value="Hello World!",
            weight=ft.FontWeight.W_700,
            size=30,
        ),
    )

ft.app(target=main)