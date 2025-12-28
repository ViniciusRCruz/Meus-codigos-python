print(10*'=', 'TABUADA 2.0',10*'=')
num = int(input('Escolha um número: '))
for c in range(0,11):
    print('{} x {} = {}'.format(num, c, (num*c)))
    