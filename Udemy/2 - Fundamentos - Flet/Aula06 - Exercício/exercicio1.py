# 1 - Faça um programa que receba dois nomes e retorne uma string no formato ["ultimoNome", "primeiroNome"].

import flet as ft

def main(page: ft.Page):
    
    def send(e):
        divName = nome.value.split()
        format.value = divName[-1] + " " + divName[0]
        format.update()

    nome = ft.TextField(
        hint_text="Insira seu nome completo...",
        capitalization=ft.TextCapitalization.WORDS,
        on_submit=send
    )

    format = ft.Text()

    page.add(nome, format)

ft.app(target=main)