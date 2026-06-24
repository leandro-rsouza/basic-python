from collections import Counter, namedtuple, deque
from operator import itemgetter

fruits = ["Maçã", "Pera", "Maçã", "Uva", "Abacaxi", "Pera"]
print(Counter(fruits)) # Lista de Frutas

game = namedtuple("game", ["name", "price"]) # Tupla nomeada
g1 = game("Playstation", 1310.50)
g2 = game("Xbox", 2410.90)
print(g1)
print(g2)

students = {"Pedro": 28, "Ana": 23, "Rafael": 19, "Jackson": 18} # Ordenação de dicionário
a = sorted(students.items(), key = itemgetter(0))
print(a)

deq = deque([20, 40, 60, 80]) # Fila em ambas as extremidades
deq.appendleft(10)
deq.append(90)
print(deq)
