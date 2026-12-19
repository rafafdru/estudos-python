from random import choice
from time import sleep

caixinha = [0, 1, 2, 3, 4, 5]

print('-=-' * 20)
print('Vou pensar em um número de 0 a 5. Tente adivinhar!')
print('-=-' * 20)

escolhido = choice(caixinha)

chute = int(input('Dê seu chute: '))
print('PROCESSANDO...')
sleep(2)

if chute == escolhido:
    print('Acertou! Eu escolhi {}'.format(escolhido))
else:
    print('Errou! Eu escolhi {}'.format(escolhido))