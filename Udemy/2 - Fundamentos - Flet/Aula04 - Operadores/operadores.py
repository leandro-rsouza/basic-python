import flet as ft

def main(page: ft.Page):
    def change(e):
        nota1.value = num1.value
        nota2.value = num2.value
        operator.value = int(op.value)
        match operator.value:
            case 1:
                operator.value = "+"
            case 2:
                operator.value = "-"
            case 3:
                operator.value = "x"
            case 4:
                operator.value = "/"
        result.value = " "
        page.update()

    def calculate(e):
        nota1.value = int(num1.value)
        nota2.value = int(num2.value)
        operation = int(op.value)
        match operation:
            case 1:
                result.value = f"= {nota1.value+nota2.value}"
            case 2:
                result.value = f"= {nota1.value-nota2.value}"
            case 3:
                result.value = f"= {nota1.value*nota2.value}"
            case 4:
                result.value = f"= {nota1.value/nota2.value:.2f}"
        result.update()
        page.update()

    num1 = ft.TextField(
        width=200,
        hint_text='Digite um número',
        input_filter=ft.NumbersOnlyInputFilter(),
        on_change=change,
    )

    num2 = ft.TextField(
        width=200,
        hint_text='Digite um número',
        input_filter=ft.NumbersOnlyInputFilter(),
        on_change=change,
    )

    nota1 = ft.Text()

    nota2 = ft.Text()

    op = ft.Dropdown(
        options=[
            ft.dropdown.Option(key=1, text='+'),
            ft.dropdown.Option(key=2, text='-'),
            ft.dropdown.Option(key=3, text='x'),
            ft.dropdown.Option(key=4, text='/'),
        ],
        value=1,
        width=70,
        on_change=change
    )

    operator = ft.Text()

    result = ft.Text()

    page.add(
        ft.Row(
            controls=[
                num1, 
                op,
                num2,
                ft.ElevatedButton(
                    text="Calcular",
                    on_click=calculate
                )
            ]
        ),
        ft.Row(
            controls=[
                nota1,
                operator,
                nota2,
                result,
            ]
        ),
    )

ft.app(target=main)