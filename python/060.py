print('CALCULO FATORIAL')
num = int(input('Digite o numero e descubra seu fatorial: '))
mult = num 
fat = 1
while mult > 0:
    print('{}'.format(mult), end='')
    print(' x ' if mult > 1 else ' = ', end='')
    fat *= mult
    mult-= 1
print(fat)