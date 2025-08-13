valor1 = int(input('Digite um valor: '))
valor2 = int(input('Digite outro valor: '))

if valor1 > valor2:
    print(f'{valor1:.2f} é maior do que {valor2:.2f}!')
elif valor2 > valor1:
    print(f'{valor2:.2f} é maior do que {valor1:.2f}!')
else:
    print(f'Não exista valor maior! {valor1:.2f} e {valor2:.2f} são iguais.')
