produtos = ('Arroz', 5.00 , 'Açucar', 3.00 , 'Macarrão', 2.30, 'Sabão em pó', 5.79)
for item in range(0, len(produtos)):
    if item %2 ==0:
        print(f'{produtos[item]:.<30}', end='')
    else:
        print(f'R${produtos[item]:> 7.2f}')