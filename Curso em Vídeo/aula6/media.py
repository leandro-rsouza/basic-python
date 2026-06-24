n1 = float(input('Nota Av1: '))
n2 = float(input('Nota Av2: '))
m = (n1+n2)/2

print('Média: {:.1f}'.format(m))

if m >= 7:
    print('Aprovado!')
elif m >= 4:
    print('Recuperação!')
else:
    print('Reprovado!')
print('Boa sorte!')
