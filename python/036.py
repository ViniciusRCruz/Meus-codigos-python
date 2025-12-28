print('APROVAÇÃO DE CREDITO COMPRA DE IMÓVEL')
casa = int(input('Qual o valor da casa? R$: '))
salario = int(input('Qual o seu salario? R$: '))
ano = int(input('Em quantos anos voce quer pagar? '))
mensal = (casa/ano)/12
if (salario*30)/100 < mensal:
    print('Emprestimo negado, o valor da parcela é R${:.2f}'.format(mensal))
else:
    print('Emprestimo APROVADO, o valor da mensalidade é R${:.2f}'.format(mensal))
    