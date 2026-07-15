L = [2,20,6]

def soma (L):
    total = 0
    for e in L: 
        total +=e
    return total 
def media(L):
    return soma(L)/len(L)
print(media(L))
print(soma(L))


 