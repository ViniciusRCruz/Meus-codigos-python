media=0
velho=0
nvelho=''
contm =0
for c in range(0,4):
    nome = str(input('Digite o nome da pessoa {}: '.format(c + 1)))
    idade = int(input('A idade da pessoa {}: '.format(c+1)))
    sexo = str(input('O sexo da pessoa {}, Responda com M ou F: '.format(c+1))).upper()
    media = media +idade
    if sexo in 'Mn' and idade > velho :
         nvelho = nome
         velho = idade
    if sexo in 'Ff' and idade < 20:
        contm = +1 
print('A media de idade desse grupo é {}'.format(media/4))
print('O homem mais velho é {}, com {} anos'.format(nvelho, velho))
print('{} mulheres com menos de 20 anos'.format(contm))
