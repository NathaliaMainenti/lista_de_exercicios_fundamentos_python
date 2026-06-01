# Faça um programa que lê as duas notas parciais obtidas por um aluno numa disciplina ao longo de um semestre, e 
# calcule a sua média. A atribuição de conceitos obedece à tabela abaixo:

# Média de Aproveitamento  Conceito
# Entre 9.0 e 10.0         A
# Entre 7.5 e 9.0          B
# Entre 6.0 e 7.5          C
# Entre 4.0 e 6.0          D
# Entre 4.0 e zero         E
# O algoritmo deve mostrar na tela as notas, a média, o conceito correspondente e a mensagem “APROVADO” se o conceito for A, B ou C ou “REPROVADO” se o conceito for D ou E.

nota_1 = int(input('Insira a primeira nota: '))
nota_2 = int(input('Insira a segunda nota: '))
media = (nota_1 + nota_2) / 2

print(f'A primeira nota do aluno é: {nota_1:.2f}')
print(f'A segunda nota do aluno é: {nota_2:.2f}')
print(f'A média do aluno é: {media:.2f}')

def conceito():
    if media >= 9 and media <=10:
        resultado = 'A'
    if media >= 7.5 and media <=9:
        resultado = 'B'
    if media >= 6.0 and media <=7.5:
        resultado = 'C'
    if media >= 4.0 and media <=6.0:
        resultado = 'D'
    if media >= 0.0 and media <=4.0:
        resultado = 'E'
    return resultado

print(f'O conceito do aluno é: {conceito()}')

if conceito() == 'A' or conceito() == 'B' or conceito() == 'C':
    print('Aprovado')
else:
    print('Reprovado')

