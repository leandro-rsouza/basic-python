# *args -> Utilizamos quando não temos certeza de quantos argumentos serão repassados. São repassados como uma tupla.
# **kwargs -> Também podem ser repassados em forma de chave para cada argumento, ou seja, como um dicionário.

def sum(*num):
    total = 0
    for n in num:
        total += n
    print(f"Soma é {total}")

print("-"*50)
sum(5,2,3,6)
sum(7,3,5,8,2,1)

def create_person(**data):
    for k, v in data.items():
        print(f"{k}: {v}")
    print("-"*50)

print("-"*50)
create_person(name="Carlos", age=27, genere="Masculino")
create_person(name="Maria", age=21, genere="Feminino")
create_person(name="Fernando", age=31, genere="Masculino")
create_person(name="Felipe", age=20, genere="Masculino")