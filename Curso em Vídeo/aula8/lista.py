#Lista podem ser modificadas

n = [0,2,6,7,9,10,16]

print(f'Essa lista tem {len(n)} itens', end=': ')

print(n)

n[5] = 17
n.append(19)
n.insert(3, 4) #Inserir 4 na posição 3
n.insert(6,1)
n.pop(0)

print(f'Agora tem {len(n)} itens', end=': ')

print(n)

n.sort()

print('Ordenado:', n)

n.sort(reverse=True)

print('Invertido:', n)


