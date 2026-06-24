from random import sample

num = list(range(1,10))
m = sample(num, 9)
n = int(input('Digite um número para tabuada: '))
    
i = 0
while i < 9:
    r = n * m[i]
    print('{} x {} ='.format(n, m[i]), end='')
    res = int(input(' '))
    if res != r:
        print('Erroooooouuuuuu!!!')
        break;
    i += 1
if m == 9:
    print('Você acertou todas!')
else:
    print(f'Seu recorde é o nível {i+1}')
print('Fim do jogo!')
