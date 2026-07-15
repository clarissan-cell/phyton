#30 folha de pagamento 
valor=float(input('quanto você ganha por hora? '))
horas=int(input('quantas horas você trabalha por mês? '))

bruto= valor*horas
sindi= bruto * 3/100
fgts= bruto * 11/100

if bruto <= 900:
  ir= 0
elif 900 < bruto <=1500:
  ir= (bruto*5)/100
elif 1500 < bruto <=2500:
  ir= (bruto*10)/100
else:
  ir= bruto * 20/100

  descontos= sindi + ir
  liquido= bruto - descontos
print(f'salário bruto: R$',bruto)
print(f'quanto pagou ao sindicato: R$',sindi)
print(f'quanto pagou ao INSS: R$',ir)