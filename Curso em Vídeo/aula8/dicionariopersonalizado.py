pessoa = dict()
pf = list()

for c in range(0,3):
    pessoa['nome'] = str(input('Digite o nome: '))
    pessoa['idade'] = str(input('Digite a idade: '))
    pf.append(pessoa.copy())

for e in pf:
    for k, v in e.items():
        print(f'{k}: {v}')
