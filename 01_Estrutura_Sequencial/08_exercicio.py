# Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.
valor_hora = float(input("Quanto você ganha por hora? "))
horas_trab = int(input("Quantas horas você trabalhou?"))
salario = valor_hora * horas_trab
print(f"O seu salário no mês foi de {salario:.2f}.")