# Faça um programa que verifique se uma letra digitada é "F" ou "M". Conforme a letra escrever:
# F - Feminino
# M - Masculino
# Sexo Inválido.

sexo = str(input('Insira o sexo: '))
sexo_tratado = sexo.upper()
if sexo_tratado == 'F':
    print('F - Feminino.')
elif sexo_tratado == 'M':
    print('M - Masculino.')
else:
    print('Sexo Inválido.')