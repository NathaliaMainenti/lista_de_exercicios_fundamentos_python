# Faça um programa que verifique se uma letra digitada é vogal ou consoante.
letra = (str(input('Insira uma letra: '))).lower()
vogal = ['a', 'e', 'i', 'o', 'u']
consoante = ['b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 
            'n', 'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'y', 'z']
if letra in vogal:
    print('É uma vogal.')
elif letra in consoante:
    print('É uma consoante.')
else:
    print('Não é uma vogal nem uma consoante.')