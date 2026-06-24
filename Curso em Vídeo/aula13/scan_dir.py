import os

try:
    entradas = os.scandir('meu_diretorio')
    for obj in entradas:
        print('===================================================')
        print(obj)
        print('===================================================')
        print('Nome:', obj.name)
        print('Caminho:', obj.path)
        print('É um diretório:', obj.is_dir())
        print('É um arquivo:', obj.is_file())

        if obj.is_file():
            print('Tamanho do arquivo:', obj.stat().st_size, 'B')
except FileNotFoundError as erro:
    print('Este caminho não existe!')
except NotADirectoryError as erro:
    print('Este caminho não é um diretorio')
finally:
    print('===================================================')
    print('Finalizado!')
    print('===================================================')