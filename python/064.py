cont = 0
soma = 0
n = int(input('Digite um valor [999 para parar] : '))
while n != 999:
    cont += 1
    soma += n
    n = int(input('Digite um valor [999 para parar] : '))
print('Forarm digitados {} números e a soma entre eles é {}'.format(cont,soma))
