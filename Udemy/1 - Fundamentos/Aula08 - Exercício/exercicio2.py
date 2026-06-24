frase = input("Digite uma frase: ")

palavras = frase.split()
inverterPalavras = " ".join(palavras[::-1])
print(inverterPalavras)