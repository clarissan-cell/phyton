# Tuplas e listas

# zip é uma função integrada que recebe duas ou mais sequências e devolve uma lista de tuplas
# onde cada tupla contém um elemento de cada sequência

s = 'abcm'
t = [0, 1, 2]

for pair in zip(s, t): # [("a",0), ("b",1),("c",2)]
    print(pair)