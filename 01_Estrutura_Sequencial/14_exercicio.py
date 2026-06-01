# João, um pescador, comprou um microcomputador para controlar o rendimento diário de seu trabalho. 
# Toda vez que ele traz um peso de peixes maior que o estabelecido pelo regulamento de pesca do estado de 
# São Paulo (50 quilos) deve pagar uma multa de R$ 4,00 por quilo excedente. João precisa que você faça um 
# programa que leia a variável peso (peso de peixes) e calcule o excesso. Gravar na variável excesso a quantidade 
# de quilos além do limite e na variável multa o valor da multa que João deverá pagar. Imprima os dados do programa 
# com as mensagens adequadas.



peso_peixe = float(input("Insira o peso do peixe em kg: "))
excesso = (peso_peixe - 50)
multa = excesso * 4

print(f'O peso do peixe é de: {peso_peixe:.2f} kg.')

if peso_peixe > 50:
    print(f'O excesso é igual a: {excesso:.2f} kg.')
else:
    print(f'O peso é menor que 50 kg, não há excesso.')

if peso_peixe > 50: 
    print(f"A multa é igual a: {multa:.2f} reias.")
else:
    print(f'O peso é menor que 50 kg, não há multa.')
    