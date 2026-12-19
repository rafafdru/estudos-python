d = int(input('Insira a distância da viagem em Km: '))

if d <= 200:
    v_km = 0.50
else:
    v_km = 0.45

v_total = d * v_km

print('O valor da sua passagem é de R${:.2f}'.format(v_total))