a = float(input('Tamanho do lado A: '))
b= float(input('Lado B: '))
c= float(input('Lado C: '))

if(b-c)<a and a < (b+c) or (a-c)<b and b<((a+c)) or (a-b)<c and c<(a+b) :
    print( 'é triangulo')
else:
    print('não triangulo')    
