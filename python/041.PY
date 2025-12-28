from datetime import date
ano = int(input('Digite o ano de nascimento do atleta: '))
atual = date.today().year
cat = atual-ano
if cat <= 9 :
    print('Atleta Mirim')
elif cat <= 14 :
    print('Atleta Infantil')
elif cat <= 19 :
    print('Atleta Junior')
elif cat <= 25 :
    print('Atleta senior')
else:
    print('Atleta master')
    