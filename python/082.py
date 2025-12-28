valores = list()
par = list()
impar = list()
while True:
    a = int(input('Digite um valor: '))
    valores.append(a)
    resp= str(input('Quer continuar? [S/N] '))
    if resp in "nN":
        break
for n in valores:
    if n%2 ==0:
        par.append(n)
    else: 
        impar.append(n)
print(f'Voce digtou: {valores}')
print(f'Os pares são {par}')
print(f'Os impares são {impar}')

