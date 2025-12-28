km = float(input('Quantos Km rodou o carro: '))
dia = int(input('Quantos dias: '))
pDia = dia*60
pKm = km * 0.15
preco = pKm + pDia
print('O total a Pagar da diaria é {} por {} dias rodados'.format(pDia,dia))
print('O valor por km é {} por {} KM rodados'.format(pKm,km))
print('TOTAL A PAGAR: R$ {}'.format(preco))
 