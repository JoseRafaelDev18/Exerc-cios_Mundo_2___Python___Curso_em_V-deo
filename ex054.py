from datetime import date
contadora = 0
contador = 0

for i in range(1, 8):
    ano = int(input('Digite o ano de nascimento: '))
    atual = date.today().year - ano
    if atual >= 21:
        contadora += 1
    else:
        contador += 1

print(f'{contadora} dessas pessoas são maiores e {contador} são menores!')
