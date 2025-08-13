import datetime
ano = int(input('Digite o seu ano de nascimento: '))
anoatual = datetime.date.today().year
idade = anoatual - ano

print(f'Você tem {idade} anos!')

if idade <= 9:
    print('Você é um(a) atleta Mirim!')
elif idade <=14:
    print('Você é um(a) atleta Infantil!')
elif idade <= 19:
    print('Você é um(a) atleta Junior!')
elif idade <= 25:
    print('Você é um(a) atleta Sênior!')
else:
    print('Você é um(a) atleta Master!')
