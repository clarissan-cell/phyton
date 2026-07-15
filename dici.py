# obtencçao do preço com um dicionário 

tabela = {
    "alface" : 2.0,
    "banana" : 3.9,
    "tomate" : 5.86
          }
frase = 'fim'
while frase == "fim" :
    produto = input("digite o nome do produto ou fim para encerrar : ")
    if produto == 'fim' :
        print('encerrado')
    elif produto in tabela : # verifica se o produto está na tabela 
            print(f"preço{tabela[produto]:5.2f}")
    else:
            print('não encontrado')
del tabela['alface']
print (tabela)
