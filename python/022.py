nome = str(input('Digite seu nome: '))
print('Seu nome em minusculo {}'.format(nome.upper()))
print('Seu nome em maiusculo {}'.format(nome.lower()))
print('Seu nome tem {} letras'.format(len(nome.strip()) - nome.count(' ')))
print(nome.find(' '))


