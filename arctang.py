exp=1
sinal=1
arctan=0
x=int(input('qual o valor de x?'))

for i in range(50):
      termo= sinal*(x**exp)/exp
      arctan+= termo
      sinal*= -1
      exp+=2

print(arctan) # e+27 (significa elevado = expoente )

 