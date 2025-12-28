salario = float(input('Qual o seu salario R$: '))
if salario >= 1250:
    novosalario = (salario *10 )/100 + salario
else: novosalario = (salario * 15)/100 + salario

print('O novo salario é: R${} '.format(novosalario))
