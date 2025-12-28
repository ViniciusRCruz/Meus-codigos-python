sexo = str(input('Digite o seu sexo [M/F]: ')).strip().upper()[0]
while sexo not in 'MF':
    sexo = str(input('Dados invalidos. Digite novamente: ')).strip().upper()[0]
print('O sexo {} registrado.'.format(sexo))
