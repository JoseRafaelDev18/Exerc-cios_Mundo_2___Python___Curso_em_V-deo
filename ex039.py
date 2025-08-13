import datetime
nascimento = int(input('Qual seu ano de nascimento? '))
idade = datetime.date.today().year - nascimento

if idade < 18:
    falta = 18 - idade
    if falta > 1:
        print(f'Você ainda não pode se alistar! Faltam {falta} anos!')
    elif falta == 1:
        print(f'Você ainda não pode se alistar! Falta {falta} ano!')

elif idade > 45:
    passou = idade - 45
    if passou > 1:
        print(f'Você já passou da idade permitada para se alistar em {passou} anos!')
    elif passou == 1:
        print(f'Você já passou da idade permitada para se alistar em {passou} ano!')

elif idade == 18:
    print(f'Você deve se alistar!')

elif idade == 45:
    print(f'Este é seu ultimo ano para realizar o alistamento!')

else:
    restam = 45 - idade
    if restam > 1:
        print(f'Você ainda pode e deve se alistar! \nAinda te restam {restam} anos para se alistar!')
    elif restam == 1:
        print(f'Você ainda pode e deve se alistar! \nAinda te restam {restam} ano para se alistar!')
