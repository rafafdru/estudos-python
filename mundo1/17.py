from math import hypot

cat_o = float(input('Digite o comprimento do cateto oposto: '))
cat_a = float(input('Digite o comprimento do cateto adjacente: '))

hip = hypot(cat_o, cat_a)

print('O comprimento da hipotenusa é {}'.format(hip))

