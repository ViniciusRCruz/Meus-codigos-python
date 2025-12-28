cont = n = soma= 0
while True:
    n = int(input('Digite um numero (999 para parar): '))
    if n == 999:
        break
    cont += 1
    soma += n
print(f'Voce digitou {cont} numeros e a soma é {soma} ')
