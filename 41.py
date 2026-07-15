# posto de combustível
litros=float(input('qual o número de litros abastecidos?'))
tipodC=input('qual o tipo de combustível? A-álcool, G-gasolina').upper()
preço_litro=1.9

if tipodC == "A" :
    
   preço_litro= 1.9

if litros <= 20:
   desconto1=preço_litro*(litros*3/100)
   print(desconto1)
else:
    desconto2=preço_litro*(litros*4/100)
    print(desconto2)
