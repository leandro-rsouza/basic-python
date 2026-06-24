bimestres = 4
nomeAluno = input("Digite o nome do aluno: ")

total = 0
for i in range(bimestres):
    nota = int(input(f"Digite a nota do {i+1}º bimestre: "))
    total += nota

media = total / 4

if media >=7:
    print(f"Aluno aprovado com média de {media}!")
else:
    print(f"Aluno reprovado com média de {media}!")