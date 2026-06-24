palavra = input("Digite um Palíndromo: ").lower()

invertida = palavra[::-1]

print(f"Sim, {palavra} é um palíndromo!" if invertida == palavra else f"Não, {palavra} não é um palindromo!")