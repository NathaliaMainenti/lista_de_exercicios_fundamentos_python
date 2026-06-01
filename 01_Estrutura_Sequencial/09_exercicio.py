# Faça um programa que peça a temperatura em graus Fahrenheit, transforme e mostre a temperatura em graus Celsius.
temp_f = float(input("Insira a temperatura em Fahrenheit: "))
temp_c = 5 * ((temp_f-32) / 9)
print(f"A temperatura em Celsius é igual a {temp_c:.2f}.")