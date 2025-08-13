numero = int(input('Digite o número: '))
print('=' * 25)
print('''Faça sua escolha: 
[ 1 ] converter para Binário
[ 2 ] converter para Octal
[ 3 ] converter para Hexadecimal''')
escolha = int(input('Escolha: '))

if escolha == 1:
    print(f'{numero} convertido em binário é {bin(numero)[2:]}')
elif escolha == 2:
    print(f'{numero} convertido para octal é {oct(numero)[2:]}')
elif escolha == 3:
    print(f'{numero} convertido para hexadicimal é {hex(numero)[2:]}')
else:
    print('Opção inválida!')
