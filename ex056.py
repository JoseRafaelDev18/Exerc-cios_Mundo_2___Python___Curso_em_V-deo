idade = 0
media = 0
maior = 0
menor = 0

for i in range(1, 5):
    print('=' * 5, f'{i}a PESSOA', '=' * 5)
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).upper().strip()
    media += idade

    if sexo == 'M':
        if idade > maior:
            maior = idade
            nomemaior = nome

    if sexo == 'F' and idade < 20:
        menor += 1

mediaf = media / 4

print(f'\nA média de idade do grupo é {mediaf}!')
print(f'O homem mais velho é {nomemaior} e ele tem {maior} anos!')
print(f'Ao todo foram {menor} mulheres com menos de 20 anos!')
