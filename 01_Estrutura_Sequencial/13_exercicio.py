# Tendo como dados de entrada um arquivo em Gigabytes, construa um algoritmo que faça a conversão para Megabytes e Kilobytes, usando as seguintes fórmulas:
# Para Megabytes: Gigabytes * 1024
# Para Kilobytes: Gigabytes * 1024 * 1024
# Responda o tamanho do arquivo em Megabytes e o tamanho em Kilobytes.

arquivo_gb = float(input("insira o valor do arquivo em GB: "))
arquivo_mb = arquivo_gb * 1024
arquivo_kb = arquivo_mb * 1024 * 1024
print(f'O tamanho do arquivo em Megabytes é igual a: {arquivo_mb:.2f} MB.')
print(f'O tamanho do arquivo em Kilobytes é igual a: {arquivo_kb:.2f} KB.')
