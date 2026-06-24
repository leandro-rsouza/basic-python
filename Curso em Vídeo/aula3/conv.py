print('CONVERSOR DE MEDIDAS')

n = float(input('Digite O Valor Em Metros: '))

km = n/1000
hm = n/100
dam = n/10
dm = n * 10
cm = n * 100
mm = n * 1000

print('{}km'.format(km))
print('{}hm'.format(hm))
print('{}dam'.format(dam))
print('{}dm'.format(dm))
print('{}cm'.format(cm))
print('{}mm'.format(mm))
