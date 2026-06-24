from datetime import datetime 

quebra = '\n'

termos = ['Arroz', 'Feijao', 'Batata']
frase1 = '\n'.join(termos)
frase2 = f'Eu amo comer amoras no cafe{quebra}'

with open('String.txt', 'w') as arquivo:
    arquivo.write(frase1 +'\n')

    arquivo.write('--------------------------------------\n')

    arquivo.write(frase2)
    arquivo.write('Numeros de "amo" na frase: ' + str(frase2.count('amo')) + '\n')
    termo = frase2.split()
    arquivo.write('Numeros da palavra "amo" na frase: ' + str(termo.count('amo')) + '\n')

    data = datetime.now()
    data_formatada = f'A data no formato BR: {data:%d/%m/%Y}\n'
    arquivo.write(data_formatada)

    arquivo.write('--------------------------------------\n')

    lista = ['Uva', 'Melancia', 'Abacate', 'Abacaxi', 'Acerola']
    for fruta in lista:
        arquivo.write(f'Fruta: {fruta:8} - Numero de letras: {len(fruta):2} \n')

