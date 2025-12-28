from random import randint
pc = cont = 0
print('VAMOS JOGAR PAR OU IMPAR')
while True:
    n = int(input('Digite um valor: '))
    pi = str(input('[P/I] ')).split()[0].upper()
    pc = randint(0,10)
    soma = n+pc
    
    print('=-'*10)
    if (soma)%2 == 0 :
        print(f'O computador escolheu {pc}. a soma deu {soma} é PAR')
        if pi == 'P':
            print('Venceu')
            cont +=1
        else:
            print('Perdeu')
            break
    else:
        print(f'O computador escolheu {pc}. a soma deu {soma} é IMPAR')
        if pi == 'I':
            print('Venceu')
            cont +=1
        else: 
            print('Perdeu')
            break
print(f'FIM! Voce venceu {cont} vezes') 
