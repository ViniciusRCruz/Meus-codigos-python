lista = list()
while True:
    a = int(input('Digite um valor: '))
    resp = str(input('Quer continuar? [S/N]'))
    lista.append(a)
    if resp in "nN":
        break
print(f'Foram digitados {len(lista)} números')
lista.sort(reverse = True)
print(f'Os números em forma decrescente {lista}')    
if 5 in lista:
    print('O valor 5 foi encontrado na lista>')
else:
    print('O valor 5  Não foi encontrado.')
