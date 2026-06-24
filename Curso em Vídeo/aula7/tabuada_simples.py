m = 0
n = int(input('Digite um número para tabuada: '))
while m < 9:
    m += 1
    r = n * m
    print('{} x {} ='.format(n, m), end='')
    res = int(input(' '))
    if res != r:
        print('Erroooooouuuuuu!!!')
        break;
if m == 9:
    print('Você acertou todas!')
else:
    print(f'Seu recorde é o nível {m}')
print('Fim do jogo!')
