#Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. 
# Calcule e mostre o total do seu salário no referido mês, sabendo-se que são descontados 11% para o 
# Imposto de Renda, 8% para o INSS e 5% para o sindicato, faça um programa que nos dê:

#salário bruto.
#quanto pagou ao INSS.
#quanto pagou ao sindicato.
#o salário líquido.
#calcule os descontos e o salário líquido, conforme a tabela abaixo:

ganho_hora = float(input("Quanto você ganha por hora?"))
horas_trab = int(input("Quantas horas você trabalhou?"))
salario_bruto = ganho_hora * horas_trab
salario_ir = salario_bruto * 0.11
salario_inss = salario_bruto * 0.08
sindicato = salario_bruto *0.05
salario_liquido = salario_bruto - salario_ir - salario_inss - sindicato
print(f"+ Salário Bruto : R$ {salario_bruto:.2f}")
print(f"- IR (11%) : R$ {salario_ir:.2f}")
print(f"- INSS (8%) : R$ {salario_inss:.2f}")
print(f"- Sindicato (5%) : R$ {sindicato:.2f}")
print(f"= Salário Líquido: R$ {salario_liquido:.2f}")