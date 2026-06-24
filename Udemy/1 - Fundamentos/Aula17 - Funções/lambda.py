is_even = lambda num: num % 2 == 0
reverse = lambda name: name[::-1]
div = lambda x,y: x / y if x > 0 else "Erro, numerador não pode ser zero!"

number = int(input("Digite um número para verificar se é par: "))
print(f"Sim, {number} é par!" if is_even(number) else f"{number} não é par!")

name = input("Digite um nome para colocá-lo ao contrário: ")
print(reverse(name))

num1 = int(input("Digite o numerador: "))
num2 = int(input("Digite o denominador: "))
print(div(num1, num2))