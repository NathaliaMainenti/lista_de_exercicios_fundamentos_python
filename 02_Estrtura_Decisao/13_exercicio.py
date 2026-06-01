# Faça um programa que leia um número e exiba o dia correspondente da semana. (1-Domingo, 2- Segunda, etc.), 
# se digitar outro valor deve aparecer valor inválido

num_dia_semana = str(input('Insira um número que corresponda ao dia da semana: '))
if num_dia_semana == '1':
    print('1-Domingo')
elif num_dia_semana == '2':
    print('2-Segunda')
elif num_dia_semana == '3':
    print('3-Terça')
elif num_dia_semana == '4':
    print('4-Quarta')
elif num_dia_semana == '5':
    print('5-Quinta')
elif num_dia_semana == '6':
    print('6-Sexta')
elif num_dia_semana =='7':
    print('7-Sábado')
else:
    print('Valor Inválido')
