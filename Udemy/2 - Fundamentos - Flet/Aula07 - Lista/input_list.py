import flet as ft

def main(page: ft.Page):

    aluno = list()
    pessoa = list()
    
    def add(e):
        aluno.append(name.value.title())
        aluno.append(age.value)
        pessoa.append(aluno[:])
        aluno.clear()
        register.controls.append(ft.Text(value=pessoa))
        register.update()

    name = ft.TextField(
        hint_text="Digite seu nome",
        capitalization=ft.TextCapitalization.WORDS
    )

    age = ft.TextField(
        hint_text="Digite sua idade",
        input_filter=ft.NumbersOnlyInputFilter()
    )

    register = ft.Column()

    page.add(
        ft.Row(
            controls=[
                name, 
                age,
                ft.ElevatedButton(
                    text="Enviar",
                    on_click=add
                ),
            ],
        ),
        register
    )

ft.app(target=main)