def lin():
    print('=' * 30)

lin()
print('       LOJA OLIVEIRA     ')
lin()


#Programa principal:
preco = float(input('Preço das compras: R$ '))
print('''FORMAS DE PAGAMENTO
[ 1 ] à vista dinheiro/cheque
[ 2 ] à vista cartão
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão''')
opcao = int(input('Qual é a opção? '))

if opcao == 1:
    total = preco - (preco * 10 / 100)
elif opcao == 2:
    total = preco - (preco * 5 / 100)
elif opcao == 3:
    total = preco / 2
elif opcao == 4:
    total = preco + (preco * 20 / 100)
print(f'Sua compra no valor de R${preco:.2f} vai custar R${total:.2f}')


