# Faça um programa que peça um valor e mostre na tela se o valor é positivo ou negativo.
valor = float(input('Insira o valor: '))
if valor > 0:
    print('Valor Positivo.')
elif valor == 0:
    print('Valor Neutro.')
else:
    print('Valor Negativo.')