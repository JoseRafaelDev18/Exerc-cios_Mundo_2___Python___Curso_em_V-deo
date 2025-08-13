termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))

print(f'{termo}', end = ' -> ')
for i in range(1, 10):
    termo += razao
    print(f'{termo}', end = ' -> ')
print('Acabou!!!')
