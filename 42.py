#feira
morango_kg = float(input("Digite a quantidade de morangos (kg): "))
maca_kg = float(input("Digite a quantidade de maçãs (kg): "))


if morango_kg <= 5:
    preco_morango = 2.50
else:
    preco_morango = 2.20

if maca_kg <= 5:
    preco_maca = 1.80
else:
    preco_maca = 1.50


total = (morango_kg * preco_morango) + (maca_kg * preco_maca)


if (morango_kg + maca_kg > 8) or (total > 25):
    desconto = total * 0.10
else:
    desconto = 0


valor_final = total - desconto

print(f"Valor total sem desconto: R$ {total:.2f}")
print(f"Desconto aplicado: R$ {desconto:.2f}")
print(f"Valor a pagar: R$ {valor_final:.2f}")
