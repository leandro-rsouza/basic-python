num1 = int(input("Digite o Primeiro Número: "))
num2 = int(input("Digite o Segundo Número: "))

print("\n======================\n")
print("Soma:", num1+num2)
print("Subtração:", num1-num2)
print("Multiplicação:", num1*num2)
print("Divisão:", num1/num2)

media = (num1+num2)/2

print("Resultado da Média:", media)

print("\n======================\n")
print(f"Potência de {num1} elevado a {num2}:", num1**num2)
print("Resto da Divisão:", num1%num2)
print("Divisão Inteira:", num1//num2)

print("\n======================\n")
media += 1
print("Valor da Média Somando Mais Um:", media)

media -= 2
print("Valor da Média Atual Subtraindo Menos Dois:", media)

media *= 2
print("Valor da Média Atual Multiplicando Dois:", media)

media /= 2
print("Valor da Média Atual Dividindo Por Dois:", media)