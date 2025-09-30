# Seu código de inicialização do acumulador aqui
total = 0
# Seu código para pedir o preço do primeiro produto aqui
produto = float(input("digite o preço:"))
# Laço: Enquanto o produto não for 0, continue...
while produto != 0:
    if produto > 0:
        total += produto
    else:
        print("digite um número positivo.")
    produto = float(input("digite o preço:"))
print("o valor total é", total)