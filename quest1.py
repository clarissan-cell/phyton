def contar_ocupados(m):
    total = 0
    for linha in m:
        for elemento in linha:
            if elemento == 'A':
                total += 1
    return total


def maior_bloco_vazio(m):
    maior = 0
    for linha in m:
        atual = 0
        for elemento in linha:
            if elemento == '.':
                atual += 1
                if atual > maior:
                    maior = atual
            else:
                atual = 0
    return maior


def validar_distancia(m):
    for linha in m:
        for i in range(len(linha) - 1):
            if linha[i] == 'A' and linha[i + 1] == 'A':
                return False
    return True


def sugerir_troca(m):
    L = len(m)
    C = len(m[0])

    for i in range(L):
        for j in range(C - 1):
            if m[i][j] == 'A' and m[i][j + 1] == '.':
                return (i, j), (i, j + 1)
            if m[i][j] == '.' and m[i][j + 1] == 'A':
                return (i, j + 1), (i, j)
    return None


# ===== ENTRADA =====
L = int(input())
C = int(input())

matriz = []
for _ in range(L):
    linha = list(input().strip())
    matriz.append(linha)

# ===== PROCESSAMENTO =====
ocupados = contar_ocupados(matriz)
maior_vazio = maior_bloco_vazio(matriz)
distancia_ok = validar_distancia(matriz)
troca = sugerir_troca(matriz)

# ===== SAÍDA =====
print(f"Ocupados: {ocupados}")
print(f"MaiorVazioHorizontal: {maior_vazio}")
print("DistanciaOK: SIM" if distancia_ok else "DistanciaOK: NAO")

if troca:
    origem, destino = troca
    print(f"Troca: ({origem[0]},{origem[1]}) -> ({destino[0]},{destino[1]})")
else:
    print("Troca: -")
