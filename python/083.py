lista = list()
leve = list()
pesado = list()
while True:
    nome = str(input('Digite o nome: '))
    lista.append(nome)
    peso = int(input('Peso: '))
    lista.append(peso)
    resp= str(input('Quer continuar [S/N] '))
    
    if resp in "nN":
        break
print(f'Foram cadastradas {len(lista)/2} pessoas')
for n, p in enumerate(lista):
    if (n %2==1) == (max(lista)):
        print(f'O amior peso é {n} sendo {lista[n-1]}')
        
