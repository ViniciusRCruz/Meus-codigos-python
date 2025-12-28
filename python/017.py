import math
cat1 = float(input('Comprimento do cateto oposto: '))
cat2 = float(input('Comprimento do cateto adjacente: '))
'''hip = math.sqrt((cat1**2)+(cat2**2))'''
hip = math.hypot(cat1,cat2)
print(hip)
