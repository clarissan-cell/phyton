#Tuplas como valores de retorno

def min_max(t):
    return min(t), max(t)

t = (10,2,3,-8,6)
print(min_max(t))

t = ("f","z","c","b")
print(min_max(t))

t = ("a","z","Aaabgtf")
print(min_max(t))

# Quando a tupla contém letras ou palavras, a comparação é feita pela ordem alfabética, baseada na tabela ASCII. Nessa tabela, letras maiúsculas vêm antes das letras minúsculas, por isso uma palavra que começa com letra maiúscula pode ser considerada menor do que palavras com letra minúscula.
# A tabela ASCII é um padrão que associa números aos caracteres. O Python usa essa tabela para comparar letras e símbolos, o que explica por que letras maiúsculas vêm antes das minúsculas em comparações.