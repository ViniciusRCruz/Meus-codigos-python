num = int(input('Digite um valor: '))
razao = int(input('Digite a progressão da PA: '))
termo = num
for c in range(0,10):
    print(termo, end=' ')
    termo = termo+razao
    