matriz = []

for i in range(2):
    linha = []
    for c in range(2):
        valor = int(input("Digite um número: "))
        linha.append(valor)
    matriz.append(linha)

for linha in matriz:
    print(linha)



