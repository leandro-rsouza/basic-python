frase = 'essa aula está muito CHATA!'

print('Replace:', frase.replace('CHATA', 'boa'))
print('Upper:', frase.upper())
print('Lower:', frase.lower())
print('Capitalize:', frase.capitalize())
print('Title:', frase.title())

print('--------------------------------')

dividido = frase.split()

print('Split:', dividido)
print('Imprimindo caracter na frase dividida:', dividido[2][0])
print('Join:',' '.join(dividido))

print('--------------------------------')

outra = '   Aprenda essa porra!   '

print(outra)
print(outra.strip()) #rsrtip: Remove espaços na direita.
                     #lstrip: Remove espaços na esquerda.


