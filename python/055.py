maior=0
menor=0
for c in range(0,5):
    peso = float(input('Digite o peso: '))
    menor = peso
    if peso > maior:
        maior = peso
    if peso < menor:
        menor = peso
        
print('O Maior peso é {}, e o menor é {}'.format(maior, menor))
