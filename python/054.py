from datetime import date
atual = date.today().year
maior = 0
menor = 0
for c in range (0,7):
    nas = int(input('Digite o ano de nascimento da pessoa {}: '.format(c+1)))
    if  atual - nas >= 21:
        maior = +1
    else: 
        menor = +1
print('O numero de pessoas de maior é {}, pessoas de menor {}'.format(maior, menor))
