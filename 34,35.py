# equação de segundo grau
a=float(input('informe o valor de a:'))
if a == 0:
  print('não é uma equação do segundo grau')
else:
 b=float(input('informe o valor de b:'))
 c=float(input('informe o valor de c:'))
 # calcular delta
 delta=(b**2-4*a*c)
 print('delta é:',delta)
if delta < 0:
  print('não possui raizes reais')
elif delta == 0:
  raiz= -b/(2*a)
  print('possui apenas uma raiz real',raiz)
else:
  print('possui duas raizes reais')
  x1=(-b+delta**0.5)/(2*a)
  x2=(-b-delta**0.5)/(2*a)
  print(f'as raizes são {x1} e {x2}')
