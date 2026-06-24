import os

try:
    os.mkdir('meu_diretorio')
    print('Diretório Criado!')
except PermissionError as erro:
    print('Erro: Não há permissão para criar o diretório!')
    print('Erro: ', erro.__class__)
except FileExistsError as erro:
    print('Erro: O diretório já existe!')
    print('Erro: ', erro.__class__)
finally:
    print('Finalizado!')