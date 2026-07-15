# 27 preço de 3 produtos, decidindo o mais barato
p1=float(input('digite o preço do primeiro produto: '))
p2=float(input('digite o preço do segundo produto: '))
p3=float(input('digite o preço do terceiro produto: '))
if p1<p2 and p1<p3:
    print('o menor preço é',p1)
elif p2<p1 and p2<p3:
           print('o menor preço é',p2)
else:
    print('o menor preço é',p3)