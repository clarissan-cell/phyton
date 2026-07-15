#38 caixa eletronico
valor=int(input('digite o valor a ser sacado entre R$10 e R$600 :'))
if valor >=10 and valor <=600:
  cem= int(valor/100)
  valor= valor % 100

  cinquenta= int(valor/50)
  valor= valor % 50

  dez= int(valor/10)
  valor= valor % 10

  cinco= int(valor/5)
  valor= valor % 5

  um= int(valor/1)
  valor= valor % 1
  print('notas de R$100,00 =',cem)
  print('notas de R$50,00 =',cinquenta)
  print('notas de R$10,00 =',dez)
  print('notas de R$5,00 =',cinco)
  print('notas de R$1,00 =',um)
else:
  print('valor inválido')
  
