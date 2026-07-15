n1=int(input('digite o primeiro termo: '))
n2=int(input("digite o segundo termo: "))
n=int(input('informe o numero de termos: '))
print(n1)
print(n2)
if n >=3:
   for i in range(3,n+1):
       if (i % 2 == 0):
          termo = n2 + n1

       else:
        termo = n2 - n1
       n1 = n2
       n2 = termo
       print(termo)
else:
  print(' a série não pode ser gerada!')