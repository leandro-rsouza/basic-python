produto = dict()
lista = list()
t = 0.0

for c in range(0,5):
    produto['nome'] = str(input('Digite o produto: ')).title()
    produto['preco'] = float(input('Digite o preço: '))
    lista.append(produto.copy())

    t += produto['preco']

print('---------------------------')
print('Cadastro de compras: ')
print('---------------------------')

for l in lista:
    for p, v in l.items():
        print(f'{p}: {v}')
    print('---------------------------')
print('Preço total da compra {:.2f}'.format(t))
print('---------------------------')

