def fatorial(num):
    if num == 1:
        return 1
    else:
        return (num * fatorial(num - 1))
    
number = int(input("Digite um número: "))
print(f"O fatorial de {number} é {fatorial(number)}")