import math

a = float(input('Digite o valor do cateto oposto: '))
b = float(input('Digite o valor do cateto adjacente: '))

aq = math.pow(a, 2)
bq = math.pow(b, 2)
c = aq + bq

print('O valor da hipotenusa é {:.2f}'.format(math.sqrt(c)))
