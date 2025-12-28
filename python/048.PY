print(10*'=','Soma Numeros Impares multipols de 3 de 1 a 500:', 10*'=')
soma = 0
for c in range(1, 500, 2 ):
    if c % 3==0:
        soma = soma + c
print(soma)