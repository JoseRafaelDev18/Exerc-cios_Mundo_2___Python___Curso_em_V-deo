nota1 = float(input('Digite sua primeira nota: '))
nota2 = float(input('Digite sua segunda nota: '))
media = (nota1 + nota2) / 2

if media > 10:
    print('Você digitou notas que formam uma média maior do que 10!')
elif media >= 7:
    print('Você foi aprovado!')
elif media >=5 and media < 7:
    print('Você está em recuperação!')
else:
    print('Você está reprovado!')
