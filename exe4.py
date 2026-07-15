#ler 20 numeros e separar entre impar e par
par = []
impar = []
list = []

for i in range(20):
    n = int(input('digite um número : '))
    list.append(n)
    if n % 2 == 0:
        par.append(n)
    else:
        impar.append(n)

print(list)
print('par =',par)
print('impar =' ,impar)

