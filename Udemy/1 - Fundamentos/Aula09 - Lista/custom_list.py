aluno = list()
pessoa = list()

for c in range(0,3):
    print("-"*50)
    aluno.append(str(input("Digite o nome: ").title()))
    aluno.append(int(input("Digite a idade: ").title()))
    pessoa.append(aluno[:])
    aluno.clear()
print("-"*50+"\n", pessoa, "\n"+"-"*50)