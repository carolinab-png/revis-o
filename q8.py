# Acumulador para o total (float)
total_gasto = 0

# Contador para o número de despesas (int)
num_despesas = 0
valor_despesa = float(input("digite o preço"))
while valor_despesa != 0:
    if valor_despesa > 0:
        total_gasto= total_gasto + valor_despesa
        num_despesas+=1
        valor_despesa = float(input("digite o preço"))
    else:
        print("valor inválido, tente novamente")
        valor_despesa = float(input("digite o preço"))
        
