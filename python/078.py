valores = list()
for cont in range(0, 5):
    valores.append(int(input(f'Digite um valor para a posição {cont}: ')))
print(20*"=-")
print(f'Os valores digitados foram {valores}')
print(f'O maior valor digitado foi {max(valores)} nas posições', end=' ')
for c, v in enumerate(valores):
    if v == max(valores):
        print(c, end='... ')
print(f'\nO menor valor digitado foi {min(valores)} nas posições', end=' ')
for c, v in enumerate(valores):
    if v == min(valores):
        print (c, end= '... ')
print('\nCheguei ao fim da lista')
