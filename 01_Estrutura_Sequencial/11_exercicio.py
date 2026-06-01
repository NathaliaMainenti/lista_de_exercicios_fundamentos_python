# Faça um programa que peça 2 números inteiros e um número real. Calcule e mostre:

# O produto do dobro do primeiro com metade do segundo .
# A soma do triplo do primeiro com o terceiro.
# O terceiro elevado ao cubo.


numero_1 = int(input("Insira o primeiro número: "))
numero_2 = int(input("Insira o segundo número: "))
numero_3 = float(input("Insira o terceiro número: "))

resultado_1 = (2 * numero_1) * (numero_2 / 2)
resultado_2 = (3 * numero_1) + numero_3
resultado_3 = numero_3 ** 3

print(f'O produto do dobro do primeiro com metade do segunda é igual a {resultado_1:.2f}.')
print(f'A soma do triplo do primeiro com o terceiro é igual a {resultado_2:.2f}.')
print(f'O terceiro elevado ao cubo é igual a {resultado_3:.2f}.')