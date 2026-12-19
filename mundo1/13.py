salario = float(input('Digite o salário do funcionário: '))

novo_salario = salario + (salario * 15/100)

print('O novo salário do funcionário é R${:.2f}'.format(novo_salario))
