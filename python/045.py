import random
print('#'*15, ' PEDRA, PAPEL, TESOURA ', '#'*15)
opcao = random.choice(['Pedra', 'Papel', 'Tesoura'])
player = str(input('Qual você escolhe: '))
if player.lower() == 'papel': #Comandos papel
    if opcao == 'Tesoura':
        print('Você foi cortad, Perdeu!')
    elif opcao == 'Pedra':
        print('Você Embrulhou a Pedra, Ganhou!')
    else:
        print('Empatou!')
elif player.lower() == 'pedra': #Comandos Pedra
    if opcao == 'Papel':
        print('Você foi embrulhado, Perdeu!')
    elif opcao == 'Tesoura':
        print('Voce quebrou a tesoura, Ganhou!')
    else:
        print('Empatou')
elif player.lower() == 'tesoura':
    if opcao == 'Papel':
        print('Você Cortou o papel, Ganhou!')
    elif opcao == 'Pedra':
        print('A pedra te quebrou, perdeu!')
    else: 
        print('Empatou')
else:
    print('nulo')
    
    