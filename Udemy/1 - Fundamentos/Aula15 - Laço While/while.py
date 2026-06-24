bimestres = 4
nomeAluno = input("Digite o nome do aluno: ")

i = 0
total = 0
while i < bimestres:
    nota = float(input(f"Digite a nota do {i+1}º bimestre: "))
    total += nota
    i +=1

media = total / 4
if media >= 7:
    print(f"Aluno aprovado com média {media}!")
else:
    print(f"Aluno reprovado com média {media}!")