peso = float(input('Digite seu peso: '))
altura = float(input('Digite sua altura: '))

imc = peso / (altura * altura)

print(f'\nSeu IMC é {imc:.2f}')

if imc < 18.5:
    print('\nVocê está abaixo do peso ideal!')
elif imc >= 18.5 and imc <= 25:
    print('\nVocê está no peso ideal!')
elif imc > 25 and imc <= 30:
    print('\nVocê está acima do peso ideal!')
elif imc > 30 and imc < 40:
    print('\nVocê está obeso(a)!')
else:
    print('\nVocê está em obesidade mórbida!')
