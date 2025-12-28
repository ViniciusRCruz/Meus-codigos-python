n=i=res=0
while True:
    n = int(input ('Qual numero voce quer ver a tabuada? '))
    if n < 0:
        break
    print('-' * 30)
    for i in range(1,11):
        res=n*i
        print(f'{n} X {i} = {res}')    
        i+=1
    print('-' * 30)   
print('FIM')
