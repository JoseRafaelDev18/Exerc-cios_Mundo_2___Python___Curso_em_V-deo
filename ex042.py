r1 = float(input('Digite o comprimento da primeira reta: '))
r2 = float(input('Digite o comprimento da segunda reta: '))
r3 = float(input('Digite o comprimento da terceira reta: '))

if r1 + r2 > r3 and r1 + r3 > r2 and r2 + r3 > r1:
    print('\nSua retas podem formar um ', end = '')
    if r1 == r2 == r3:
        print('triângulo equilátero!')
    #elif r1 == r2  and r1 != r3 or r1 == r3 and r1 != r2 or r2 == r1 and r2 != r3  or r2 == r3 and r2 != r1 or r3 == r1 and r3 != r2 or r3 == r2 and r3 != r1:
    elif r1 != r2 != r3 != r1:
        print('triângulo isósceles!')
    #elif r1 != r2 and r1 != r3 or r2 != r1 and r2 != r3 or r3 != r1 and r3 != r2:
    else:
        print('triângulo escaleno!')

else:
    print('\nSua retas não podem formar um triângulo!')
