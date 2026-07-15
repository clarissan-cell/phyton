matriz = []

l = int(input("linhas: "))   # solicita a quantidade de linhas
c = int(input("colunas: "))  # solicita a quantidade de colunas 

for i in range(l):
    linha = []
    for k in range(c):
        linha.append(None)
    matriz.append(linha)

for linha in matriz:
    print(linha)
