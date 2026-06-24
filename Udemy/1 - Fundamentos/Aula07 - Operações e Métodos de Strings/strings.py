description = "aprendendo python para programar"
frase_dividida = description.split() # split(',') -> Divide somente depois da vírgula
frase_junta = ' '.join(frase_dividida)

print("="*50)

print(description)
print("Tamanho da Frase:", len(description))

print("="*50)

print("Formas das Letras")
print("Frase Maiúscula:", description.upper())
print("Frase Minúscula:", description.lower())
print("Primeira Letra Maiúscula:", description.capitalize())
print("Primeira Letra de Cada Palavra Maiúscula:", description.title())

print("="*50)

print("Frase Dividida:", frase_dividida)
print("Caractere de uma Palavra da Frase Dividida:", frase_dividida[1][1])
print("Frase Junta:", frase_junta)

print("="*50)

print("Contando as Letras A:", description.count("a"))
print("Contando as Letras A da Palavra Programar:", description.count("a", 23, 31))
print("Posição da Segunda Letra A:", description.find("a", 1))

print("="*50)

outra = '   Aprenda a programar!   '

print(outra)
print(outra.replace(" ", "-"))
print(outra.strip()) #rsrtip() -> Remove espaços na direita. lstrip() -> Remove espaços na esquerda.