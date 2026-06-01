# Faça um programa que peça o raio de um círculo, calcule e mostre sua área.
import math
raio = float(input("Insira o valor do raio do cículo: "))
area = raio ** 2 * math.pi
print(f"O valor do raio do círculo é igual a {area:.2f}.")