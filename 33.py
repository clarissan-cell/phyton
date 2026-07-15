#33 lados de um triângulo
a=float(input('digite o lado a : '))
b=float(input('digite o lado b : '))
c=float(input('digite o lado c : '))
if a<b+c and b<a+c and c<a+b:
  print('é um triângulo')

  if a==b==c:
    print('equilátero')

  elif a==b or a==c or b==c:
     print('isósceles')

  else:
    print('escaleno')


else:
    print('não é um triângulo')

