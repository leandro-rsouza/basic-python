def dobro(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1

valores = []
for v in range(0,3):
    valores.append(int(input('Digite o valor: ')))
dobro(valores)
print('O dobro dos valores é:', valores)
    
