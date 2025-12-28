sn = 'S'
soma = 0
cont = menor = maior = 0
while sn == 'S':
    n = int(input('Diigite um numero: '))
    soma += n
    cont += 1
    if cont == 1:
        maior = menor = n
    else:
        if n<menor:
            menor = n
        if n>maior:
            maior = n
    sn = str(input('Quer continuar? [S/N]')).upper()
    
media = soma/cont
print('Voce digitou {} numeros'.format(cont))
print('A soma é {}'.format(soma))
print('A media é {}'.format(media))
print('Maior é {}'.format(maior))
print('Menor é {}'.format(menor))
