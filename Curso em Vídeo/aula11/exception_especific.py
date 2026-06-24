try:
    n1 = int(input('Numerador: '))
    n2 = int(input('Denominador: '))
    d = n1 / n2
except(ValueError, TypeError):
    print('Os dados que você digitou estão incorretos!')
except ZeroDivisionError as erro:
    print(f'Impossível dividir por zero! Erro em: {erro.__class__}')
else:
    print(f'O resultado é {d:.1f}')
finally:
    print('Programa Executado!')
