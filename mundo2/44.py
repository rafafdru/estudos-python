preco = float(input('Digite o preço do produto: '))
print(' ')
forma = int(input('Digite 1 para pagamento à vista no dinheiro/cheque, 2 para à vista no \n cartão, 3 para 2x no cartão e 4 para 3x no cartão: '))

if forma == 1:
    preco = preco - (preco * 10/100)
    print('Total a pagar: R${:.2f}'.format(preco))
elif forma == 2:
    preco = preco - (preco * 5/100)
    print('Total a pagar R$:{:.2f}'.format(preco))
elif forma == 3:
    print('Total a pagar R$: 2x de {:.2f}'.format(preco /2))
elif forma == 4:
    preco = preco + (preco * 20/100)
    print('Total a pagar R$: 3x de {:.2f}'.format(preco /3))
else:
    print('Digitação inválida, tente novamente.')