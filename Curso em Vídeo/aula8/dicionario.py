pessoa1 = {'nome':'Carlos', 'idade':25}
pessoa1['peso'] = 63.5

print('Nome:', pessoa1['nome'])
print('Idade:', pessoa1['idade'])
print('Peso:', pessoa1['peso'])

print('----------------------------------')

pessoa2 = {'nome':'Leandro', 'idade':23}

for dado, valor in pessoa2.items():
    print(f'{dado}: {valor}')

print('----------------------------------')

for c in pessoa2.keys():
    print(c)

print('----------------------------------')

for dado in pessoa2.values():
    print(dado)

