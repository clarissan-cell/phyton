#53 ler um valor qualquer de x
x=int(input('qual o valor de x? '))
y=0
for i in range(x+1,x+101):
  y +=i
print("a soma é",y)