print(10*'=', 'NUMEROS PRIMOS', 10*'=')
num = int(input('Digite um numero inteiro: '))
if num % 2 != 0 and num % 3 != 0:
    print('numero primo')
elif num == 2 or num == 3:
    print('NUmero primo')
    