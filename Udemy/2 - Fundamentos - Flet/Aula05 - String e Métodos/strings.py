import flet as ft

def main(page: ft.Page):

    def join(e):
        formatName = input.value.lower().title()
        div.value = f"Nome junto: {formatName}"
        div.update()
    
        form.controls.remove(btn_join)
        form.controls.append(btn_divide)
        page.update()

    def divide(e):
        formatName = input.value.lower().title()
        divideName = formatName.split()
        div.value = f"Nome dividido: {divideName}"
        div.update()
        
        form.controls.remove(btn_divide)
        form.controls.append(btn_join)
        page.update()

    input = ft.TextField(
        hint_text='Escreva seu nome completo...',
        capitalization=ft.TextCapitalization.WORDS,
    )
    
    div = ft.Text()
    
    btn_join = ft.ElevatedButton(
        text="Juntar o nome",
        on_click=join
    )
    
    btn_divide = ft.ElevatedButton(
        text="Dividir o nome",
        on_click=divide
    )
    
    page.add(
        form := ft.Row(
            controls=[
                input,
                btn_divide,
            ]
        ),
        div,
    )

ft.app(target=main)