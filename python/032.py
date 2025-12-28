ano = int(input('Digite o ano e saiba se ele é bissexto ou não: '))
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('{} é ano BISSEXTO'.format(ano))
else: 
    print('{} não é bissexto'.format(ano))
    