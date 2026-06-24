dolar = 5.11

real = float(input('Digite O Valor A Ser Convertido Em Dolar: '))

conv = real / dolar

print('Seu Valor De R${:.2f} Em Dolar É: US${:.2f}'.format(real, conv))
