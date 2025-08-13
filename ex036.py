imovel = float(input('Digite o valor do imóvel: '))
salario = float(input('Digite o valor do seu salário: '))
anos = int(input('Em quantos anos você vai pagar o imóvel? '))
maximo = salario * 0.3

meses = anos * 12
prestacao = imovel / meses

print(f'\nPara pagar uma casa de {imovel}R$ em {anos} anos, a prestação seria definida em um valor de {prestacao:.2f}R$')

if prestacao > maximo:
    print('\nNegado! O valor da prestação excedeu o limite de 30% do seu salário!')
elif prestacao <= maximo:
    print(f'\nVocê deve pagar {prestacao:.2f}R$ mensalmente em {meses} parcelas.')
