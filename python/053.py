print(10*'=', 'DESCUBRA PALINDROS', 10*'=')
frase = str(input('Digite a frase: ')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso =junto[::-1]
'''for letra in range(len(junto)-1,-1,-1):
    inverso += junto[letra]'''
if inverso == junto:
    print('Temos um palindro')
    print(junto, inverso)
else:
    print('não é palindro')