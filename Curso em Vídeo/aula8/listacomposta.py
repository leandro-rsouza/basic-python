pessoa = list()
pf = list()

for c in range(0,3):
    pf.append(str(input('Digite o nome: ')))
    pf.append(int(input('Digite a idade: ')))
    pessoa.append(pf[:]) # Criando uma cópia
    pf.clear()
print(pessoa)
print(f'Qual idade de {pessoa[2][0]}? {pessoa[2][1]}')
    
