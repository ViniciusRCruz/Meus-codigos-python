valores = list()
for n in range(0,5):
    a = int(input('Digite um valor: '))
    if n == 0 or a > valores [-1]:
        valores.append(a)
        print('Adionado ao final da lista')
    else:
        pos = 0 
        while pos < len(valores):
            if n <= valores[pos]:
                valores.insert(pos,a)
                print(f'adicionado na posição {pos} da lista....')
                break
            pos +=1
print('=-'*20)
print(f' Os valores digitados em ordem são {valores}')