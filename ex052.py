num = int(input('Digite o número: '))
total = 0
for i in range(1, num + 1):
    if num % i == 0:
        total += 1

if total == 2:
    print('\nÉ primo!')
else:
    print('\nNão é primo!')
