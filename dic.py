
tabela = {
    "alface": 0.45,
    "batata": 0.70,
    "maça": 0.80
}
print(tabela["batata"]) 
print (tabela)
tabela["maça"] = 2.90 # alteramos o valor associado à chave 
print(tabela["maça"])
tabela["cebola"] = 5.90 # criamos uma nova chave, que é adicionada ao dicionário 
print(tabela)
print('manga'in tabela) # verifica se a chave percente ao dicionário, nesse caso = false 
print('maça'in tabela) # nesse caso = True 
print(tabela.keys()) # lista de chaves
print(tabela.values()) # lista de valores associados 
# os metódos key() e values() retornam geradores e podem ser utilizados diretamente dentro de um for ou transforma-los em lista usando a função list 