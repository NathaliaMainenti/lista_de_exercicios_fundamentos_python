# Faça um programa que pergunte o preço de três produtos e informe qual produto você deve comprar, 
# sabendo que a decisão é sempre pelo mais barato:

produto_1 = float(input('Insira o preço do produto 1: '))
produto_2 = float(input('Insira o preço do produto 2: '))
produto_3 = float(input('Insira o preço do produto 3: '))

if produto_1 < produto_2 and produto_1 < produto_3:
    print(f'Você deve comprar o produto 1.')
elif produto_2 < produto_1 and produto_2 < produto_3:
    print(f'Você deve comprar o produto 2.')
elif produto_3 < produto_1 and produto_3 < produto_2:
    print(f'Você deve comprar o produto 3.')
else:
    print(f'Os produtos são iguais.')