print('Sequencia de fibonacci')
num = int(input('Quantos termos quer saber: '))
n1 = 0
n2 = 1
print('{} - {}'.format(n1, n2), end='')
while num > 0: 
    n3 = n1+n2
    n1=n2
    n2=n3
    print(' - {}'.format(n3),end='')
    num -= 1 
print(' - FIM')