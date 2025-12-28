import random
aleatoris = tuple(random.randint(1,10)for _ in range (5))

print(f'Os numeros gerados são {aleatoris}')
print(f'O menor numero é {min(aleatoris)}')
print(f'O maior numero é {max(aleatoris)}')
    
