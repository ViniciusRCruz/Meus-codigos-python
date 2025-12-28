pessoa = list()
galera = list()
mai = men = 0
while True:
    pessoa.append(str(input('Nome :')))
    pessoa.append(float(input('Digite o peso: ')))
    if len(galera) == 0:
        mai = men= pessoa[1]
    else: 
        if pessoa[1] > mai:
            mai = pessoa[1]
        if pessoa[1] < men:
            men = pessoa[1]
            
    galera.append(pessoa[:])
    pessoa.clear()
    resp = str(input('Quer continuar? [S/N]: '))
    if resp in "nN":
        break


print(f'foram cadastradas {len(galera)} pessoas')
print(f'O maior peso foi {mai}kg')
for p in galera:
    if p[1] == mai:
        print(p[0])
    
print(f'O menor peso foi {men}kg')   
for p in galera:
    if p[1] == men:
        print(p[0])
         