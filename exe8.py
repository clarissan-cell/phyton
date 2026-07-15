
L = []

soma = 0

for i in range (3):
    num = int(input(f"Digite o {i+1}º numero inteiro : "))
    L.append(num)
    soma = sum([x**2 for x in L])
print(f"A soma do quadrado dos elementos é {soma}")
