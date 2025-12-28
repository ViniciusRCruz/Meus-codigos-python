from time import sleep
v1 = int(input('Digite um valor: '))
v2 = int(input('Digite outro valor: '))
opcao =0
while opcao !=5:
    print(10*'=', 'MENU',10*'=','\n[1]SOMAR\n[2]MULTIPLICAR\n[3]MAIOR\n[4]NOVOS NUMEROS\n[5]SAIR')
    opcao = int(input())
    if opcao == 1:
        print( 'A soma de {} + {} = {}'.format(v1,v2,v1+v2))
    elif opcao == 2:
        print('A multiplicação de {} X {} = {}'.format(v1,v2,v1*v2))
    elif opcao == 3:
        if v1 == v2:
            print('São iguais')
        if v1>v2:
            print('O maior é {}'.format(v1))
        else:
            print('O maior é {}'.format(v2))
    elif opcao == 4:
        print('Digite novos numeros ')
        v1 = int(input('primeiro valor: '))
        v2 = int(input('segundo valor: ')) 
    elif opcao == 5:
        print('Finalizando')
    else:
        print('Opção Invalida!') 
        
    sleep(1) 
print('Fim do programa! volte sempre')
exit()
