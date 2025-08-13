nome = str(input('Digite seu nome: ')).upper().strip()
palavras = nome.split()
junto = ''.join(palavras)
inverso = ''
for i in range(len(junto) - 1, -1, -1):
    inverso += junto[i]
if junto == inverso:
    print('É palindromo!')
else:
    print('Não é palindromo!')