n = ('zero','um', 'dois', 'tres', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')
a = int(input('Digite um numero de 1 a 20: '))
while a not in range(0,20): 
    print('tente novamente')
    a = int(input('Digite um numero de 1 a 20: '))
    
print(f'Voce digitou o numero {n[a]}')
