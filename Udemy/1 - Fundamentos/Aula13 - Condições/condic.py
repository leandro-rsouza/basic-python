print("-"*50)
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

print("-"*50)
print("Selecione a operação:")
print("Adição: '+' \nSubtração: '-' \nMultiplicação: '*' \nDivisão: '/'")

op = input("-> ")
print("-"*50)

if op == '+':
    print('O resultado da soma é', num1+num2)
elif op == '-':
    print('O resultado da subtração é', num1-num2)
elif op == '*':
    print('O resultado da multiplicação é', num1*num2)
elif op == '/':
    if num2 != 0:
        print('O resultado da divisão é {:.1f}' .format(num1/num2)) # print(f'O resultado da divisão é {result:.1f}')
    else:
        print('Erro de divisão por zero!')

else:
    print('Resposta Irreconhecida, selecione as seguintes operações: (+ - * /)')

print("-"*50)