dias = int(input('Digite a quantidade de dias do aluguel do carro: '))
km_percorridos = float(input('Digite a distância percorrida em km: '))

valor_dias = dias * 60
valor_km = km_percorridos * 0.15

valor_total = valor_dias + valor_km

print('O valor total a pagar é R${:.2f}'.format(valor_total))
