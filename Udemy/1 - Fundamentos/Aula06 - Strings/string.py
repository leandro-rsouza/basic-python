# Python é Case Sensitive

movieName = "Top Gun"
OtherName = "top gun"
movieDescription = """
    O filme Top Gun é um filme sobre aviação do genêro de ação e aventura
    muito bem criticado na indústria.
"""

print("="*50)
print("Top Gun é igual a top gun?")
print("Sim" if movieName == OtherName else "Não")
print("="*50)

print("="*50)
print(movieDescription)
print("="*50)

string = "filme" in movieDescription

print("="*50)
print("Existe a palavra 'filme' na descrição?")
print("Sim" if string else "Não")
print("="*50)
