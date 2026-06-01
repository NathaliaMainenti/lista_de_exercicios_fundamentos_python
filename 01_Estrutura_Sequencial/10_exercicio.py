# Faça um programa que peça a temperatura em graus Celsius, transforme e mostre em graus Fahrenheit.
temp_c = float(input("Insira a temperatura em Celsius: "))
temp_f = (temp_c * 9/5) + 32
print(f"A temperatura em Fahrenheit. é igual a {temp_f:.2f}.")