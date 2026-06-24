# 3 - Verifique se uma string fornecida é um palíndromo.

import flet as ft

def main(page: ft.Page):

    def reverse(e):
        revWord = word.value[::-1]
        if word.value.lower() == revWord.lower():
            page.add(
                ft.Text(value=f"Sim, {word.value.lower()} é um palíndromo!")
            )
        else:
            page.add(
                ft.Text(value=f"{word.value.capitalize()} não é um palíndromo!")
            )

    page.add(
        ft.Text(
            value="Digite uma palavra para verificá-la se é um palíndromo",
            theme_style=ft.TextThemeStyle.HEADLINE_MEDIUM,
        ),
        ft.Row(
            controls=[
                word := ft.TextField(
                    hint_text="Digite a palavra...",
                    on_submit=reverse,
                ),
                ft.ElevatedButton(
                    text="Verificar",
                    on_click=reverse,
                )
            ]
        )
    )

ft.app(target=main)