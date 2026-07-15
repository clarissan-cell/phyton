# 37 medias
nota1=float(input('digite a primeira nota:'))
nota2=float(input('digite a segunda nota:'))
nota3=float(input('digite a terceira nota:'))
m=(nota1+nota2+nota3)/3
if m == 10:
  print("Aprovado com destinção, parabéns")
  print(f'média ='f'{m:.2f}')
elif m < 10 and m >= 7:
  print('aprovado')
  print(f'média = 'f'{m:.2f}')
else:
 print("reprovado.")
 print(f'média ='f'{m:.2f}')

