#armazenar 50 num e fazer contas 
import math 

lista = []
mult = 0
soma = 0
for i in range (50):
    n = int(input('digite um numero: '))
    lista.append(n)
soma = sum(lista)
mult = math.prod(lista)
print(lista)
print('soma =', soma)
print ('multiplicação = ', mult)