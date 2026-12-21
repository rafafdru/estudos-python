idade = int(input('Digite sua idade: '))

faltam = 18 - idade
passaram = idade - 18

if idade <= 17:
    print('Você ainda não está na idade de se alistar. Faltam {} ano(s) para o seu alistamento.'.format(faltam))
elif idade == 18:
    print('Você está na idade de se alistar.')
else:
    print('Você já passou da idade de se alistar. Passaram-se {} ano(s) da sua idade para se alistar.'.format(passaram))