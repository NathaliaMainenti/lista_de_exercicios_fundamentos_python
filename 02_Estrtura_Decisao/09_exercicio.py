# Faça um programa que leia três números e mostre-os em ordem decrescente.

numero_1 = int(input('Insira o primeiro número: '))
numero_2 = int(input('Insira o segundo número: '))
numero_3 = int(input('Insira o terceiro número: '))

if numero_1 >= numero_2 >= numero_3:
    print(numero_1, numero_2, numero_3)
elif numero_1 >= numero_3 >= numero_2:
    print(numero_1, numero_3, numero_2)
elif numero_2 >= numero_1 >= numero_3:
    print(numero_2, numero_1, numero_3)
elif numero_2 >= numero_3 >= numero_1:
    print(numero_2, numero_3, numero_1)
elif numero_3 >= numero_1 >= numero_2:
    print(numero_3, numero_1, numero_2)
elif numero_3 >= numero_2 >=numero_1:
    print(numero_3, numero_2, numero_1)
