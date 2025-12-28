km = int(input('Digite a distancia da viagem em KM: '))
if km <= 200:
    pviagem = km * 0.50
else:
    pviagem = km * 0.45
    
print('O valor da viagem é R$ {:.2f}'.format(pviagem))
