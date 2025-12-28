a = int(input('Digite um numero: '))
b = int(input('Digite outro numero: '))
c = int(input('Digite mais um numero: '))
d = int(input ('Digite o ultimo numero: '))
num = (a,b,c,d)
print(f'Voce digitou os valores {num}')
print(f'O numero 9 apareceu {num.count(9)} vezes')
if 3 in num:
    print(f'O numero 3 apareceu {num.index(3)} posicao')
else:
    print('O valor 3 não foi digitado')
print('Os valores pares digitadoas foram ', end= '')    
for n in num:
    if n%2==0:
        print(n, end=' ')

        
