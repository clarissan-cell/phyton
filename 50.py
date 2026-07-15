#50 area de quadriláteros
n=int(input("digite o numero de quadriláteros:"))

if n > 0:
 for i in range (1,n+1):
  l=float(input("digite o lado do quadrilátero:"))
  if l > 0:
    area= l**2
    print (f'a area do quadrilatero é: {area}')

else:
  print("numero invalido")