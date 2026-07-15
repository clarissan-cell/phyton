# 26 maior entre 3 números
n1=float(input('digite o primeiro número: '))
n2=float(input('digite o segundo número: '))
n3=float(input('digite o terceiro número: '))
if n1>n2 and n1>n3:
    print('o maior número é ',n1)
if n2>n1 and n2>n3:
    print('o maior número é',n2)
else:
  print('o maior número é o',n3)