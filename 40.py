#detetive
print('responda 1 para sim e 0 para não!')
t= int(input('você telefonou para a vítima?'))
ec= int(input('esteve no local do crime?'))
mv= int(input('mora perto da vítima?'))
d= int(input('devia para a vítima?'))
tr= int(input('já trabalhou com a vítima?'))
resposta= (t+ec+mv+d+tr)

if resposta == 1:
  print('você é inocente')
elif resposta == 2:
  print('você é suspeito.')
elif 2 < resposta < 5:
  print('você é cumplice')
else:
  print('você é culpado')