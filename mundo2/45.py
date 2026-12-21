from random import choice
from time import sleep

print('-=-' * 20)
print('Vamos jogar Jokenpô!')
print('-=-' * 20)
sleep(2)
print('JOKEEEEENPÔ!!')

jogada = int(input('Digite 0 para pedra, 1 para papel e 2 para tesoura: '))
ppt = [0, 1, 2]
jogada_pc = choice(ppt)

print('PROCESSANDO...')
sleep(2)

if jogada == 0 and jogada_pc == 0:
    print('EMPATE! Também joguei pedra.')
elif jogada == 0 and jogada_pc == 1:
    print('HAHA, GANHEI! Eu joguei papel.')
elif jogada == 0 and jogada_pc == 2:
    print('VOCÊ VENCEU! Eu joguei tesoura.')
elif jogada == 1 and jogada_pc == 0:
    print('VOCÊ VENCEU! Eu joguei pedra.')
elif jogada == 2 and jogada_pc == 0:
    print('HAHA, GANHEI! Eu joguei pedra.')
elif jogada == 1 and jogada_pc == 1:
    print('EMPATE! Eu também joguei papel.')
elif jogada == 1 and jogada_pc == 2:
    print('HAHA, GANHEI! Eu joguei tesoura.')
elif jogada == 2 and jogada_pc == 1:
    print('VOCÊ VENCEU! Eu joguei papel.')
elif jogada == 2 and jogada_pc == 2:
    print('EMPATE! Eu também joguei tesoura.')
else:
    print('Digito inválido, tente novamente! \n Os dígitos válidos são 1, 2 e 3.')