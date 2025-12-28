from datetime import date
ano = int(input('Digite o ano de nascimento: '))
atual = date.today().year
idade = atual-ano
if idade == 18:
    print('Você tem 18 anos! Hora de se alistar.')
elif idade > 18:
    print('Já passou o tempo de alistamento, já passou {} anos'.format(idade-18))
else: 
    print('Ainda não, tem apenas {} anos, faltam {} anos'.format(idade, 18- idade))
