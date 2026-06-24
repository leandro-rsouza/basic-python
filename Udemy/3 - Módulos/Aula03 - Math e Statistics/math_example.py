import math

print(f"Número de Pi: {math.pi:.2f}") # Número de Pi
print(f"Número de Euler: {math.e:.2f}") # Número de Euler

num1 = float(input("Digite um número decimal para arredondar ou acuminar: "))
num2 = int(input("Digite um número para saber o fatorial: "))

print(f"O número {num1} arredondado fica {math.ceil(num1)}")
print(f"O número {num1} acuminado fica {math.floor(num1)}")

print(f"O fatorial de {num2} é {math.factorial(num2)}")

print(f"O número 4 elevado a 3 é igual a {math.pow(4,3)}")
print(f"A raiz quadrada de 169 é igual a {math.sqrt(169)}")
print(f"O máximo divisor comum de 8 e 20 é igual a {math.gcd(8, 20)}")