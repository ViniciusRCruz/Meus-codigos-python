nome = str(input('Digite um nome: ')).strip()
print('Tem {} letras "A" '.format(nome.lower().count('a')))
print('A primeira letra "A" na posição {}'.format(nome.lower().find('a')+1))
print('A ultima letra "A" na posição {}'.format(nome.lower().rfind('a')+1))
