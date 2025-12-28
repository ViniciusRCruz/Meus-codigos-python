num = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razao da PA: '))
termo = num
c = 1
total = 0
m = 10 
while m != 0:
    total = total + m   
    while c <= total:
        print('{} - '.format(termo), end='')
        termo += razao
        c += 1
    print('Pause')
    m = int(input('\nQuantos termos a mais: ')) 
    
print('O programa encerrou com {} termos de PA'.format(total))   

