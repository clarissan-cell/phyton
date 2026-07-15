def calcular_imposto(valor):
    if valor < 1000:
        imposto = valor * 0.1
    elif valor < 2000:
        imposto = valor * 0.13
    else :
        imposto = valor * 0.2
    return imposto 

preco_prod1 = 2500
imposto_prod1 = calcular_imposto(preco_prod1)
print(imposto_prod1)
