vel = int(input('Digite a velocidade: '))
if vel > 80:
    print('VOCÊ FOI MULTADO!')
    multa = (vel - 80) * 7
    print('A multa a pagar é R$ {:.2f}'.format(multa))
    