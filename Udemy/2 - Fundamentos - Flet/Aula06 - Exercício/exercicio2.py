# 2 - Inverta a ordem das palavras em uma string.

import flet as ft

def main(page: ft.Page):

    def rev(e):
        divString = string.value.split()
        reverse.value = divString[::-1]
        reverse.update()

    string = ft.TextField(
        hint_text="Digite uma frase...",
        on_submit=rev
    )

    reverse = ft.Text()

    page.add(string, reverse)

ft.app(target=main)
