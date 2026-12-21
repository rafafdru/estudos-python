numero = int(input('Digite um número inteiro: '))
escolha = int(input('Digite 1 para conversão para binário, 2 para octal e 3 para hexadecimal: '))

if escolha == 1:
    print('{} em binário é igual a {}'.format(numero, bin(numero)[2:]))
elif escolha == 2:
    print('{} em octal é igual a {}'.format(numero, oct(numero)[2:]))
else:
    print('{} em hexadecimal é igual a {}'.format(numero, hex(numero)[2:]))