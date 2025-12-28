a = int(input('Digite um numero: '))
b = int(input('mais um numero: '))
c = int(input('mais um numero: '))

if a>b and b>c:
    print('O maior {} e o menor {}'.format(a,c))
if a>b and c>b:
    print('O maior {} e o menor {}'.format(a,b))
if b>a and a>c:
    print('O maior {} e o menor {}'.format(b,c))
if b>a and c>a: 
    print('O maior {} e o menor {}'.format(b,a))
if c>a and a>b:
    print('O maior {} e o menor {}'.format(c,b))
if c>a and b>a:
    print('O maior {} e o menor {}'.format(c,a))



