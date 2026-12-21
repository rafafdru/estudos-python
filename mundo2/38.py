n1 = int(input('Digite um número inteiro: '))
n2 = int(input('Digite outro número inteiro: '))

if n1 > n2:
    print('O valor do número 1 ({}) é maior que o valor do número 2 ({})'.format(n1, n2))
elif n2 > n1:
    print('O valor do número 2 ({}) é maior que o valor do número 1 ({})'.format(n2, n1))
else:
    print('Os dois valores são iguais')