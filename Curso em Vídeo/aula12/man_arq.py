import os

arquivo = open("Teste.txt", "r") # Caminho Relativo / "r" -> Abre o arquivo para leitura.
# arquivo = open("E:\Biblioteca\Documentos\Estudos\Python\Python\aula12\Teste.txt") # Caminho Absoluto

print(arquivo)
print(os.path.relpath(arquivo.name)) # os.path.abspath(arquivo.name) -> Retornar o Caminho Absoluto
print('Modo do Arquivo:', arquivo.mode)


for linha in arquivo:
    print(repr(linha))
arquivo.seek(0) # arquivo.seek(0) -> Retorna o cursor para o início do arquivo. / seek(n) -> "n" é a linha onde será posicionado o cursor.
# Impressão por laço de repetição é o mais adequado para arquivos grandes.


conteudo = arquivo.readline() # read() -> Retorna tudo em uma única linha. / readlines() -> Retorna tudo em forma de uma lista.
prox_conteudo = arquivo.readline()
#readline() -> Posiciona o cursor no final do arquivo.

print(repr(conteudo))
print(repr(prox_conteudo))
print('Tipo do Arquivo:', type(conteudo))
print('Tipo de Arquivo:', type(prox_conteudo))

arquivo.close()
print('Arquivo Fechado:', arquivo.closed)
