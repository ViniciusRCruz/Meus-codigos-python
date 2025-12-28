pedal = (
    "bicicleta", 
    "pedal", 
    "ciclovia", 
    "capacete", 
    "freio", 
    "marchas", 
    "pneu", 
    "pedaleira", 
    "guidao", 
    "selim"
)
for p in pedal:
    print(f'\nNa palavra {p} temos ', end=' ')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end= ' ')
    
        