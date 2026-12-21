#A enumeração dos exercícios segue a partir do último exercício do mundo 1, não sendo zerada por conta do início do mundo 2

valor = float(input('Digite o valor do imóvel: '))
salario = float(input('Digite seu salário: '))
anos = int(input('Digite em quantos anos deseja quitar o imóvel: '))

parcela = valor / (anos * 12)

if parcela <= 30/100 * salario:
    print('Empréstimo aprovado!')
else:
    print('Empréstimo negado.')