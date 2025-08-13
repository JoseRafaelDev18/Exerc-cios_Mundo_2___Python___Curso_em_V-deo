num = int(input('Digite o número para ver sua tabuada: '))
print('\n')
for i in range(1, 11):
    total = num * i
    print(f'{num} x {i} = {total}')
