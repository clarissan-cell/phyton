#peso ideal 
h=float(input('qual a sua altura em metros? '))
s=input('qual o seu sexo? F ou M : ').upper()

if s == "M":
  pi = (72.7 * h) - 58
  print(f'seu peso ideal é 'f'{pi:.2f}''kg')
elif s == "F":
  pi = (62.1 * h) - 44.7
  print(f'seu peso ideal é 'f'{pi:.2f}''kg')


