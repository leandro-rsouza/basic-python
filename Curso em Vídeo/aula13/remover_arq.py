import os

try:
    os.remove('meu_diretorio/teste.txt')
    print('Removendo Arquivo!')
except FileNotFoundError as erro:
    print('Este arquivo não existe!')
    print('Erro: ', erro.__class__)
except IsADirectoryError as erro:
    print('Este arquivo é um diretório!')
    print('Erro: ', erro.__class__)
finally:
    print('Finalizado!')