print('=' * 25)
print('Bem vindo a nossa loja!')
print('=' * 25)

print('Escolha um dos três produtos: \n1 - para Iphone 16 Pro Max (R$:10.000,00) \n2 - para Samsung S25 Ultra (R$:7.000,00) \n3 - para Motorola Edge 60 Ultra (R$:6.000,00)')
print( '-' * 25)
escolha = int(input('\nDigite: '))

if escolha == 1:
    print('\nInforme a forma de pagamento: \n1 - para dinheiro ou pix (desconto de 10%) \n2 - para 1x no cartão (desconto de 5%) \n3 - para 3x no cartão (sem juros) \n4 - para 10x no cartão (juros de 20%)')
    escolha = int(input('\nDigite: '))
    if escolha == 1:
        print(f'O total a pagar à vista ou no pix é {10000 * 0.90}R$!')
    elif escolha == 2:
        print(f'O total a pagar em 1x no cartão é {10000 * 0.95}R$ em uma parcela única!')
    elif escolha == 3:
        print(f'O total a pagar em 2x no cartão é {10000}R$ em três parcelas de {10000 / 3}R$!')
    elif escolha == 4:
        print(f'O total a pagar em 10x no cartão é {10000 * 1.20}R$ em dez parcelas de {10000 * 1.20 / 10}R$')
    else:
        print('\nNúmero inválido!')

elif escolha == 2:
    print('\nInforme a forma de pagamento: \n1 - para dinheiro ou pix (desconto de 10%) \n2 - para 1x no cartão (desconto de 5%) \n3 - para 3x no cartão (sem juros) \n4 - para 10x no cartão (juros de 20%) ')
    escolha = int(input('\nDigite: '))
    if escolha == 1:
        print(f'O total a pagar à vista ou no pix é {7000 * 0.90}R$!')
    elif escolha == 2:
        print(f'O total a pagar em 1x no cartão é {7000 * 0.95}R$ em uma parcela única!')
    elif escolha == 3:
        print(f'O total a pagar em 3x no cartão é {7000}R$ em três parcelas de {7000 / 3}R$!')
    elif escolha == 4:
        print(f'O total a pagar em 10x no cartão é {7000 * 1.20}R$ em dez parcelas de {7000 * 1.20 / 10}R$')
    else:
        print('\nNúmero inválido!')

elif escolha == 3:
    print('\nInforme a forma de pagamento: \n1 - para dinheiro ou pix (desconto de 10%) \n2 - para 1x no cartão (desconto de 5%) \n3 - para 3x no cartão (sem juros) \n4 - para 10x no cartão (juros de 20%) ')
    escolha = int(input('\nDigite: '))
    if escolha == 1:
        print(f'O total a pagar à vista ou no pix é {6000 * 0.90}R$!')
    elif escolha == 2:
        print(f'O total a pagar em 1x no cartão é {6000 * 0.95}R$ em uma parcela única!')
    elif escolha == 3:
        print(f'O total a pagar em 3x no cartão é {6000}R$ em três parcelas de {6000 / 3}R$!')
    elif escolha == 4:
        print(f'O total a pagar em 10x no cartão é {6000 * 1.20}R$ em dez parcelas de {6000 * 1.20 / 10}R$')
    else:
        print('\nNúmero inválido!')

else:
    print('\nNúmero inválido!')
