from time import sleep
from random import randint
computador = randint(0, 2)

print('*' * 25)
print('Faça sua escolha: \n1 - para pedra \n2 - para papel \n3 - para tesoura')
print('*' * 25)

escolha = str(input('Escolha: '))

if escolha == '1':
    print('\n')
    sleep(1)
    print('JO')
    sleep(1)
    print('KEN')
    sleep(1)
    print('PO!!!')
    sleep(1)
    print('\n')
    print('*=*' * 20)
    print('Você escolheu pedra!')
    if computador == 0:
        print('O computador escolheu pedra!')
        print('*=*' * 20)
        print('\nEmpate!')
    elif computador == 1:
        print('O computador escolheu papel!')
        print('*=*' * 20)
        print('\nO computador venceu!')
    else:
        print('O computador escolheu tesoura!')
        print('*=*' * 20)
        print('\nO computador perdeu!')

if escolha == '2':
    print('\n')
    sleep(1)
    print('JO')
    sleep(1)
    print('KEN')
    sleep(1)
    print('PO!!!')
    sleep(1)
    print('\n')
    print('*=*' * 20)
    print('Você escolheu papel!')
    if computador == 1:
        print('O computador escolheu papel!')
        print('*=*' * 20)
        print('\nEmpate!')
    elif computador == 2:
        print('O computador escolheu tesoura!')
        print('*=*' * 20)
        print('\nO computador venceu!')
    else:
        print('O computador escolheu pedra!')
        print('*=*' * 20)
        print('\nO computador perdeu!')

if escolha == '3':
    print('\n')
    sleep(1)
    print('JO')
    sleep(1)
    print('KEN')
    sleep(1)
    print('PO!!!')
    sleep(1)
    print('\n')
    print('*=*' * 20)
    print('Você escolheu tesoura!')
    if computador == 2:
        print('O computador escolheu tesoura!')
        print('*=*' * 20)
        print('\nEmpate!')
    elif computador == 0:
        print('O computador escolheu pedra!')
        print('*=*' * 20)
        print('\nO computador venceu!')
    else:
        print('O computador escolheu papel!')
        print('*=*' * 20)
        print('\nO computador perdeu!')

elif escolha != '3' and escolha != '2' and escolha != '1':
    print('\nEscolha inválida!')
