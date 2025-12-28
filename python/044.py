valor = float(input('Qual o valor do produto:R$  '))
print('='*30)
pag = int(input('QUal a forma de pagamento?\n1- À vista (dinheiro ou cheque)- 10% desconto\n2- Cartão à vista - 5% desconto\n3- 2x Cartão - sem desconto\n4- 3x ou mais Cartão de credito - 20% de juros \n'))
if pag == 1:
    preco = valor-(valor*10.0)/100
    print( 'O total a pagar é R$ {:.2f}'.format(preco))
elif pag == 2:
    preco = valor-(valor*5.0)/100
    print( 'O total a pagar é R$ {:.2f}'.format(preco))
elif pag == 3:
    preco = valor
    parcela = valor / 2
    print( 'O total a pagar é R$ {:.2f}, em 2 parcelas de R${:.2f}'.format(preco, parcela))
elif pag == 4:
    preco = valor +(valor*20.0)/100
    qtdparcel = int(input('Quantas parcelas: '))
    precoparcel = preco/qtdparcel
    print( 'O total a pagar é R$ {:.2f}, em {} parcelas de R${:.2f}'.format(preco,qtdparcel,precoparcel))
else:
    print('Opção invalida')
