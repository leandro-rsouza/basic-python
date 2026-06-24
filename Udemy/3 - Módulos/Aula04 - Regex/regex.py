import re

text = "Udemy - uma plataforma de muitos cursos"
match = re.search(r'muitos cursos', text) # r -> raw string (string bruta)

print(f"Índice Incial: {match.start()}")
print(f"Índice Final: {match.end()}")

# Buscando o índice que possui ponto
site = "http://udemy.com"
match = re.search(r'\.', site)
print(match)

# Buscando uma lista de caracteres dentro de uma frase
pattern = "[a-m]"
result = re.findall(pattern, text)
print(result)

# Verificando o ínicio de uma string
rule = '^A'
phrases = ['A casa está suja', 'O chão está limpo', 'Vamos passear']
for f in phrases:
    if re.match(rule, f):
        print(f'Sim, corresponde: {f}')
    else:
        print(f'Não corresponde: {f}')

# Verificando o final de uma string
rule_end = '!$'
phrase = 'O dia está lindo!'
match = re.search(rule_end, phrase)
if match:
    print('Sim, corresponde!')
else:
    print('Não corresponde!')