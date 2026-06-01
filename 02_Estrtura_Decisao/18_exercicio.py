# Faça um programa que peça uma data no formato dd/mm/aaaa e determine se a mesma é uma data válida.
dia = int(input('Insira o dia: '))
mes = int(input('Insira o mês: '))
ano = int(input('Insira o ano: '))
if (mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12) and (dia >= 1 and dia <= 31):
    print('Data Válida')
elif (mes == 4 or mes == 6 or mes == 9 or mes == 11) and (dia >= 1 and dia <= 30):
    print('Data Válida')
elif mes == 2 and (dia >= 1 and dia <= 28):
    print('Data Válida')
elif mes == 2 and dia == 29 and (ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0):
    print('Data Válida')
else:
    print('Data Inválida')