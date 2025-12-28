nome = str(input('Digite o nome completo: ')).strip()
n = nome.split()
print(n[0])
print('O primeiro nome é {}'.format(n[0]))
print('O ultimo nome é {}'.format(n[len(n)-1]))

