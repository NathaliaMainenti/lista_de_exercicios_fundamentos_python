# Tendo como dados de entrada um arquivo em Gigabytes, construa um algoritmo que faça a conversão para Megabytes, usando a seguinte fórmula:
# 1 GB = 1024 MB
arquivo_gb = float(input("Insira o valor do arquivo em Gigabytes: "))
arquivo_mb = arquivo_gb * 1024
print(f"O valor do arquivo em Megabytes é igual a {arquivo_mb:.2f} MB.")