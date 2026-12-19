nome_completo = input('Digite seu nome completo: ')

print('Seu nome completo apenas com maiúsculas fica: {}'.format(nome_completo.upper()))
print('Seu nome completo apenas com minúsculas fica: {}'.format(nome_completo.lower()))
print('Seu nome completo tem {} letras'.format(len(nome_completo.replace(" ", ""))))
print('Seu primeiro nome tem {} letras'.format(len(nome_completo.split()[0])))
