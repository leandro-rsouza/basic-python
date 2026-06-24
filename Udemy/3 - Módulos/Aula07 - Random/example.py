import random

name = "Curso de Python"
numbers = [1, 2, 4, 7, 9, 12]

print(random.choice(numbers)) # Seleciona um número da lista
print(random.choice(name)) # Seleciona uma letra da string

print(random.sample(numbers, 3)) # Seleciona 3 números da lista
print(random.sample(name, 3)) # Seleciona 3 letras da string
print(random.randint(5, 15)) # Seleciona um número de 5 a 15