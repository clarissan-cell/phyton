elementos = []
fusao = []

cont = input('Deseja inserir um elemento? (s/n): ')
while cont == "s":
    el = input("Digite o elemento químico: ")
    elementos.append(el)

    temp_fusao = float(input("Digite a temperatura de fusão: "))
    fusao.append(temp_fusao)

    cont = input("Deseja inserir outro elemento? (s/n): ")

print("Lista de elementos:", elementos)
print("Pontos de fusão:", fusao)

# Criar uma cópia para não perder a ordem original
fusao_copy = fusao.copy()
fusao_copy.sort()

if len(fusao_copy) >= 2:
    segundo_maior_fusao = fusao_copy[-2]

    # Encontrar qual elemento tem esse ponto de fusão
    for i in range(len(fusao)):
        if fusao[i] == segundo_maior_fusao:
            print(f"O segundo maior ponto de fusão é {segundo_maior_fusao}°C do elemento {elementos[i]}")

print("Situação dos elementos a 25°C:")
for i in range(len(elementos)):
    if fusao[i] > 25:
        estado = "alterou o estado físico"
    else:
        estado = "não alterou o estado físico"
    print(f"- {elementos[i]}: {estado}")
