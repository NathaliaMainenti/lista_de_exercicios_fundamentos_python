# Faça um programa que leia três números e mostre o maior e o menor deles.
numero_1 = float(input('Insira o primeiro número: '))
numero_2 = float(input('Insira o segundo número: '))
numero_3 = float(input('Insira o terceiro número: '))
if numero_1 > numero_2 and numero_1 > numero_3:
    print(f'O maior número é o número 1: {numero_1}.')
elif numero_2 > numero_1 and numero_2 > numero_3:
    print(f'O maior número é o número 2: {numero_2}.')
elif numero_3 > numero_1 and numero_3 > numero_2:
    print(f'O maior número é o número 3: {numero_3}.')
else:
    print('Os números são iguais.')

if numero_1 < numero_2 and numero_1 < numero_3:
    print(f'O menor número é o número 1: {numero_1}.')
elif numero_2 < numero_1 and numero_2 < numero_3:
    print(f'O menor número é o número 2: {numero_2}.')
elif numero_3 < numero_1 and numero_3 < numero_2:
    print(f'O menor número é o número 3: {numero_3}.')
else:
    print('Os números são iguais.')