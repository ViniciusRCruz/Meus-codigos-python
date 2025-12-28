num = int(input('Digite um valor inteiro: '))
base = int(input('Qual a base de cinversão:\n1- Binaria\n2- Octal\n3- Hexadecimal\n'))
if base == 1:
    print('{}'.format(bin(num)[2:]))
elif base == 2:
    print('{}'.format(oct(num)[2:]))
elif base == 3:
    print('{}'.format(hex(num)[2:]))
else:
    print('OPÇÃO INVALIDA!')