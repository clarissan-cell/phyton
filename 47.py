#maior e menor numero entre 10
for i in range(1,11):
    num=float(input(f'digite o {i} numero: '))
    
    if i == 1:
        maior = num
        menor = num
    else:
        if num > maior :
            maior = num
        if num < menor :
            menor = num
print(' o maior número é', maior)
print(' o menor número é', menor)
        