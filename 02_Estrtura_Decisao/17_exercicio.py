# Faça um programa que peça um número correspondente a um determinado ano e em seguida informe se este ano é ou não bissexto.
#Um ano é bissexto se for divisível por 4, mas não for divisível por 100, a menos que seja divisível por 400. Isso significa que um ano é bissexto se for divisível por 4 e (não for divisível por 100 ou for divisível por 400). Por exemplo, o ano 2000 é bissexto porque é divisível por 4 e também é divisível por 400, 
# enquanto o ano 1900 não é bissexto porque é divisível por 4, mas também é divisível por 100 e não é divisível por 400.  

ano = int(input('Insira o ano: '))

if ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0):
    print('O ano é bissexto.')
else:
    print('O ano não é bissexto.')

