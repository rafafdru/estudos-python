peso = float(input('Digite seu peso em kg: '))
altura = float(input('Digite sua altura em m: '))

imc = peso / (altura ** 2)

print('Seu IMC é de {:.2f}.'.format(imc))

if imc < 18.5:
    print('Isso te classifica como Abaixo do Peso.')
elif imc >= 18.5 and imc < 25:
    print('Isso te classifica como Peso Ideal.')
elif imc >= 25 and imc < 30:
    print('Isso te classifica como Sobrepeso.')
elif imc >= 30 and imc < 40:
    print('Isso te classifica como Obesidade.')
else:
    print('Isso te classifica como Obesidade Mórbida.')
    