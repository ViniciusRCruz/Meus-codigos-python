n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1+n2)/2
if m >= 7:
    print('ALUNO APROVADO! Média {} '.format(m))
elif m >= 5 or m <= 6.9:
    print('Recuperação')
else: 
    print('REPROVADO')
    