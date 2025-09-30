CODIGOS_VALIDOS = [10, 20, 30, 98, 99]

voto = int(input("Digite seu voto: "))

while voto not in CODIGOS_VALIDOS:
    print("Voto inválido. Tente novamente.")
    voto = int(input("Digite um voto válido: "))
print("voto", voto, "registrado")