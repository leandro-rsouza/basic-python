import flet as ft

def main(page: ft.Page):
    def submit(e):
        text.value = data.value
        text.update()

    data = ft.TextField(
        width=200,
        hint_text="Digite um texto...",
        on_submit=submit,
        capitalization=ft.TextCapitalization.WORDS
    )
    
    text = ft.Text()

    page.add(
        data,
        text,
    )
ft.app(target=main)