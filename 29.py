#29 aumento de salário de colaboradores
sc = float(input('Digite o salário do colaborador: '))

if sc <= 280:
    aumento = (sc * 20) / 100
    ns = sc + aumento
elif sc > 280 and sc <= 700:
    aumento = (sc * 15) / 100
    ns = sc + aumento
elif sc > 700 and sc <= 1500:
    aumento = (sc * 10) / 100
    ns = sc + aumento
else:  # sc > 1500
    aumento = (sc * 5) / 100
    ns = sc + aumento

print(f"Salário antigo: R$",sc)
print(f"Aumento: R$",aumento)
print(f"Novo salário: R$ ",ns)



