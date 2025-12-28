totvalor = MM = PB = 0
nomeBarato = ''
while True:
     
    nomeP = str(input("Nome do Produto: "))
    precoP = float(input("Preço do Produto R$: "))
    if PB == 0:
        PB = precoP
        
    if PB > precoP:
        nomeBarato = nomeP
    
    totvalor += precoP
    if precoP >= 1000:
        MM += 1
    
    resp = " "
    while resp not in ('SN'):
        resp = str(input("Quer continuar? [S/N] ")).strip().upper()[0]
    if resp == "N": 
            break
print(f"O Valor total foi R$ {totvalor:.2f}")
print(f"{MM} Produtos custam mais que R$1000")
print(f"O produto mais barato foi o {nomeBarato} custando: R${PB}")
      