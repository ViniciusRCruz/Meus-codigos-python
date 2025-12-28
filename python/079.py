valores = list()
while True:
    a = (int(input('Digite um valor: ')))
    if a not in valores:  
        valores.append(a) 
        print('Valor adiconado com sucesso...')
    else: 
        print('Valor ja exitente na lista. ')
    resp = str(input('Quer continuar? [S/N]: '))
    if resp in 'Nn':
        break
valores.sort()
print(f'Os valores digitados foram {valores}')
        