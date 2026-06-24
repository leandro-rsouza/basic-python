arquivo = open('Texto.txt', 'w') # "w" -> Abre o arquivo já existente para escrita e substitui o conteúdo existente.

arquivo.write('Conteudo da linha 1\n')
arquivo.write('Conteudo da linha 2\n')

linhas = ['Conteudo da linha 3\n', 'Conteudo da linha 4\n']
arquivo.writelines(linhas)

arquivo_existe = open('Texto.txt', 'a') # "a" -> Abre o arquivo já existente para escrita e adiciona o conteúdo no final do arquivo.
arquivo.write('Conteudo adicional\n')

arquivo.close()

with open('Texto.txt', 'r') as arq:
    for linha in arq:
        print(linha)
    print('Fim da leitura do arquivo:', arq.name,'\n')

