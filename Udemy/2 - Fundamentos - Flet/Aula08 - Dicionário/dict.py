import flet as ft

def main(page: ft.Page):
    product = dict()
    cart = list()

    def add(e):
        product["Produto"] = name.value.title()
        product["Preço"] = float(price.value)
        cart.append(product.copy())
        
        for k, v in product.items():
            text.controls.append(
                ft.Text(value=f"{k}: {v}"),
            )

        text.controls.append(
            ft.Divider(),
        )

        text.update()

    name = ft.TextField(
        hint_text="Produto",
        capitalization=ft.TextCapitalization.WORDS,
    )

    price = ft.TextField(
        hint_text="Preço",
        input_filter=ft.NumbersOnlyInputFilter(),
    )

    text = ft.ListView()

    page.add(
        name,
        price,
        ft.Divider(),
        text,
        ft.ElevatedButton(
            text="Cadastrar",
            on_click=add
        )
    )

ft.app(target=main)