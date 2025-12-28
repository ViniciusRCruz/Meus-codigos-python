from random import randint
v = randint(0,10)
cont = 0
value =0
while value != v:
    value = int(input('Adivinhe o numero: '))
    cont += 1
    if value < v:
        print('Mais...')
    elif value > v:
        print('Menos...')
print('Acertou! com apenas {} tentativas'.format(cont))


