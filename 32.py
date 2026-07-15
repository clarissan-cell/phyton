#32 medias parciais 
#32 medias parciais 
n1=float(input('digite a primeira nota: '))
n2=float(input('digite a segunda nota: '))
media= (n1+n2)/2

if media >= 9 and media <=10:
  print('A')
  print('aprovado')
elif media >= 7.5 and media <=9 :
  print('B')
  print('aprovado')
elif media >= 6 and media <=7.5:
  print('C')
  print('aprovado')

elif media == 4 and media <=6:
  print('D')
  print('reprovado')
elif media < 4:
  print('E')
  print('reprovado')

print('nota 1 =',n1)
print("nota 2 =",n2)
print('media final =',media)