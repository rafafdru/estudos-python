#Considerando 1USD = 5.66BRL

brl = float(input('Digite uma quantia em BRL: '))

usd = brl / 5.66

print('Com {}BRL você pode comprar {:.2f}USD'.format(brl, usd))
