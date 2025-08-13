contador = 0
total = 0
for i in range(1, 7):
    num = int(input(f'Digite o {i}o valor: '))
    if num % 2 == 0:
        total += num
        contador += 1
print(f'A soma dos {contador} números pares que voce digitou é {total}!')
