a = (4, 7, 9, 10)
b = (4, 10, 11, 16, 19)
c = a + b

print(c)
print('Quantos números 4 existem:', c.count(4))
print('Qual a posição do número 10 a partir índice 4:', c.index(10,4))

print('Em ordem crescente (Serve Em String):', sorted(c))

#del(c): Deletar tupla!
