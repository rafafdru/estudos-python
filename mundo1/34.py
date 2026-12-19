salario = float(input('Digite o salário do funcionário em R$: '))

if salario > 1250.00:
    aumento = 10/100
else:
    aumento = 15/100

novo_salario = salario + (salario * aumento)

print('O novo salário do funcionário é R${}'.format(novo_salario))