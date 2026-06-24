import os
import errno

try:
    os.rmdir('meu_diretorio')
    print('Removendo Diretório!')
except FileNotFoundError as erro:
    print('Este diretório não existe!')
    print('Erro: ', erro.__class__)
except OSError as erro:
    if erro.errno == errno.ENOTEMPTY:
        print('O diretório não está vazio!')
    print('Erro: ', erro)
finally:
    print('Finalizado!')
