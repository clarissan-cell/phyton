salario = float(input("Digite o valor bruto (R$): "))

if salario <= 2112:
    ir = 0
elif salario <= 2826.65:
    ir = (salario * 0.075) - 158.40
elif salario <= 3751.05:
    ir = (salario * 0.15) - 370.40
elif salario <= 4664.68:
    ir = (salario * 0.225) - 675.49
else:
    ir = (salario * 0.275) - 884.96

if ir < 0:
    ir = 0  # garante que não apareça valor negativo

print(f"Imposto de Renda devido: R$ {ir:.2f}")
print(f"Salário líquido: R$ {salario - ir:.2f}")