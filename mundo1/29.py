velocidade = int(input('Digite a velocidade do carro em Km/h: '))

multa = 7 * (velocidade - 80)

if velocidade > 80:
    print('Velocidade excedida! Você foi multado.')
    print('Multa no valor de R${}'.format(multa))
else:
    print('Boa viagem!')
 