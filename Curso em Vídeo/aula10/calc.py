from uteis import mult

n = int(input('Digite um valor: '))
fat = mult.fatorial(n)
d = mult.dobro(n)
t = mult.triplo(n)

print(f'Fatorial de {n} é {fat}')
print(f'Dobro de {n} é {d}')
print(f'Triplo de {n} é {t}')
