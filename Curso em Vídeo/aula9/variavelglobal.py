def imprimir(b=0,c=0): #Variáveis iguais a zero as definem como nulas!
    global a
    a = 8
    b += 4
    c = 2
    print(f'O valor A é {a}')
    print(f'O valor B é {b}')
    print(f'O valor C é {c}')

a = 5
imprimir(5)
print(f'O valor de A é {a}')
