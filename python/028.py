import random
num = int(input('Pense um numero de 0 a 5: '))
v= random.randint(0, 5)
if num == v:
    print('PARABÉNS VOCE ACERTOU O NUMERO! {}'.format(v))
else: 
    print('Voce errou, o numero era {}'.formart(v))
     