# Faça um programa que peça dois números e imprima o maior deles.

numero_1 = int(input('Insira o primeiro número: '))
numero_2 = int(input('Insira o segundo número: '))

if numero_1 > numero_2:
    print("O número 1 é o maior: ", numero_1)
elif numero_1 == numero_2:
    print("Os números são iguais: ", numero_1)
else:
    print("O número 2 é o maior: ", numero_2)