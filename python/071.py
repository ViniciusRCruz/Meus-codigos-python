valor = int(input('Qual o valor do saque: R$'))
total = valor
ced = 50
numced = 0

while True: 
    if total >= ced:
        total -= ced
        numced += 1
    else : 
        if numced>0:
            print(f'total de {numced} cedulas de R${ced}')
        if ced == 50:
            ced = 20
        elif ced==20:
            ced = 10
        elif ced == 10:
            ced = 1   
        numced=0
        
        if total == 0:
            break